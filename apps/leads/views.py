import json
import threading
from datetime import timedelta

from django.contrib import messages
from django.core.cache import cache
from django.db import IntegrityError, connection
from django.db.models import Q
from django.http import Http404, JsonResponse
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.accounts.permissions import get_client_ip
from apps.core.context_processors import get_modules_map
from apps.core.models import BusinessSettings, EmailSettings
from apps.core.translations import normalize_lang, tr
from apps.core.utils import normalize_whatsapp_number, send_platform_email
from .forms import PublicContactForm, PublicQuoteForm, WhatsAppEnquiryForm
from .models import Lead, LeadActivity
from .whatsapp_service import build_lead_whatsapp_redirect, sanitize_source_url


def _require_module(key: str):
    if not get_modules_map().get(key, True):
        raise Http404("This section is currently disabled.")


def _check_rate_limit(request, bucket: str, max_hits: int = 8, window_seconds: int = 300) -> bool:
    ip = get_client_ip(request) or "unknown"
    key = f"rl_{bucket}_{ip}"
    hits = cache.get(key, 0)
    if hits >= max_hits:
        return False
    cache.set(key, hits + 1, window_seconds)
    return True


def _detect_duplicate_lead(phone: str, email: str, exclude_pk=None) -> bool:
    q = Q(phone=phone)
    if email:
        q |= Q(email__iexact=email)
    qs = Lead.objects.filter(is_deleted=False).filter(q)
    if exclude_pk:
        qs = qs.exclude(pk=exclude_pk)
    return qs.exists()


def _notify_enquiry(lead: Lead):
    cfg = EmailSettings.get_solo()
    if not cfg.is_enabled:
        return
    lang_label = "Hindi (हिंदी)" if lead.language == "hi" else "English"
    if cfg.admin_notification_email:
        send_platform_email(
            subject=f"New Solar Enquiry: {lead.customer_name} ({lead.phone})",
            body=(
                f"Name: {lead.customer_name}\n"
                f"Phone: {lead.phone}\n"
                f"Email: {lead.email or '-'}\n"
                f"Language: {lang_label}\n"
                f"Category: {lead.get_customer_category_display()}\n"
                f"City: {lead.city or '-'}\n"
                f"Source: {lead.get_enquiry_source_display()}\n"
                f"Message: {lead.message or '-'}\n"
            ),
            to_emails=[cfg.admin_notification_email],
        )
    if lead.email:
        if lead.language == "hi":
            subject = "आपकी सोलर पूछताछ के लिए धन्यवाद"
            body = (
                f"प्रिय {lead.customer_name},\n\n"
                f"हमसे संपर्क करने के लिए धन्यवाद। हमारी टीम को आपकी सोलर पूछताछ प्राप्त हो गई है "
                f"(Lead ID: {lead.lead_code or f'#{lead.pk}'}) और हम शीघ्र ही आपसे संपर्क करेंगे।\n\n"
                f"सादर धन्यवाद।"
            )
        else:
            subject = "Thank you for your solar enquiry"
            body = (
                f"Dear {lead.customer_name},\n\n"
                f"Thank you for contacting us. Our team has received your solar enquiry "
                f"(Lead ID: {lead.lead_code or f'#{lead.pk}'}) and will reach out shortly.\n\n"
                f"Best regards."
            )
        send_platform_email(
            subject=subject,
            body=body,
            to_emails=[lead.email],
        )


def _notify_enquiry_async(lead: Lead):
    """Send enquiry notification emails in a background thread so SMTP blocks/timeouts never cause HTTP 500."""
    try:
        email_cfg = EmailSettings.get_solo()
        if not (email_cfg.is_enabled and email_cfg.smtp_host):
            return
    except Exception:
        return

    def _runner(lead_obj):
        try:
            _notify_enquiry(lead_obj)
        except Exception:
            pass
        finally:
            connection.close()

    threading.Thread(target=_runner, args=(lead,), daemon=True).start()


def _same_page_redirect(request):
    return redirect(getattr(request, "original_path", None) or request.path or "/")


def contact_view(request):
    _require_module("contact")
    lang = normalize_lang(getattr(request, "LANGUAGE_CODE", "en"))
    if request.method == "POST":
        if not _check_rate_limit(request, "contact"):
            messages.error(request, tr("contact_rate_limit", lang))
            return _same_page_redirect(request)
        form = PublicContactForm(request.POST, lang=lang)
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.language = lang
            enquiry.save()
            is_dup = _detect_duplicate_lead(enquiry.phone, enquiry.email)
            lead = Lead.objects.create(
                customer_name=enquiry.customer_name,
                phone=enquiry.phone,
                email=enquiry.email,
                message=f"{enquiry.subject}\n{enquiry.message}".strip(),
                language=lang,
                enquiry_source=Lead.Source.WEBSITE_CONTACT,
                is_possible_duplicate=is_dup,
            )
            LeadActivity.objects.create(
                lead=lead,
                action="Enquiry Received",
                description=f"Lead created from public Contact Us form ({'Hindi' if lang == 'hi' else 'English'}).",
            )
            _notify_enquiry_async(lead)
            messages.success(request, tr("contact_success", lang))
            return _same_page_redirect(request)
    else:
        form = PublicContactForm(lang=lang)
    return render(request, "public/contact.html", {"form": form})


def quote_view(request):
    _require_module("quote")
    lang = normalize_lang(getattr(request, "LANGUAGE_CODE", "en"))
    initial = {}
    for field in ("customer_category", "required_capacity_kw", "monthly_electricity_bill", "monthly_consumption_kwh", "interested_service"):
        val = request.GET.get(field)
        if val:
            initial[field] = val

    if request.method == "POST":
        if not _check_rate_limit(request, "quote"):
            messages.error(request, tr("contact_rate_limit", lang))
            return _same_page_redirect(request)
        form = PublicQuoteForm(request.POST, lang=lang)
        if form.is_valid():
            lead = form.save(commit=False)
            lead.language = lang
            source = request.POST.get("enquiry_source", "")
            lead.enquiry_source = (
                Lead.Source.SOLAR_CALCULATOR
                if source == Lead.Source.SOLAR_CALCULATOR
                else Lead.Source.WEBSITE_QUOTE
            )
            lead.is_possible_duplicate = _detect_duplicate_lead(lead.phone, lead.email)
            lead.save()
            LeadActivity.objects.create(
                lead=lead,
                action="Quote Request",
                description=f"Lead created from {lead.get_enquiry_source_display()} ({'Hindi' if lang == 'hi' else 'English'}).",
            )
            _notify_enquiry_async(lead)
            messages.success(request, tr("quote_success", lang))
            return _same_page_redirect(request)
    else:
        form = PublicQuoteForm(initial=initial, lang=lang)
    return render(request, "public/quote.html", {"form": form, "enquiry_source": request.GET.get("source", "")})


def _map_customer_category(enquiry_type: str) -> str:
    et = (enquiry_type or "").lower()
    if "commercial" in et:
        return Lead.CustomerCategory.COMMERCIAL
    if "industrial" in et:
        return Lead.CustomerCategory.INDUSTRIAL
    return Lead.CustomerCategory.RESIDENTIAL


@require_POST
def whatsapp_enquiry_api_view(request):
    """
    Save a Website WhatsApp enquiry to the existing Lead model BEFORE returning
    the pre-filled wa.me link. Never claims delivery/receipt on WhatsApp.
    """
    if request.content_type and "application/json" in request.content_type:
        try:
            payload = json.loads(request.body.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return JsonResponse({"ok": False, "error": "Invalid JSON payload."}, status=400)
        if not isinstance(payload, dict):
            return JsonResponse({"ok": False, "error": "Invalid request payload."}, status=400)
    else:
        payload = request.POST

    # Idempotency check BEFORE rate-limit/create so safe retries return the saved lead
    lang = normalize_lang(payload.get("language") or request.headers.get("X-Solar-Lang") or getattr(request, "LANGUAGE_CODE", "en"))
    raw_token = str(payload.get("submission_token") or "").strip()[:64]
    biz = BusinessSettings.get_solo()
    wa_target = normalize_whatsapp_number(biz.whatsapp_number)
    if not wa_target:
        return JsonResponse(
            {
                "ok": False,
                "error": (
                    "व्यवसाय का व्हाट्सएप नंबर कॉन्फ़िगर नहीं है। कृपया संपर्क फ़ॉर्म का उपयोग करें या हमें कॉल करें।"
                    if lang == "hi"
                    else "Business WhatsApp number is not configured. Please use the Contact form or call us."
                ),
            },
            status=400,
        )

    if raw_token:
        existing = (
            Lead.objects.filter(is_deleted=False, whatsapp_submission_token=raw_token)
            .select_related("interested_service", "interested_product")
            .first()
        )
        if existing:
            wa_url = build_lead_whatsapp_redirect(existing, biz.whatsapp_number, biz.business_name, lang=lang)
            return JsonResponse({
                "ok": True,
                "duplicate_prevented": True,
                "lead_id": existing.pk,
                "lead_code": existing.lead_code,
                "language": existing.language,
                "status": existing.get_status_display(),
                "source": existing.get_enquiry_source_display(),
                "whatsapp_url": wa_url,
                "message": (
                    f"पूछताछ पहले ही सेव हो चुकी है (Lead ID: {existing.lead_code})। व्हाट्सएप खुल रहा है..."
                    if lang == "hi"
                    else f"Enquiry already saved (Lead ID: {existing.lead_code}). Opening WhatsApp..."
                ),
            })

    if not _check_rate_limit(request, "whatsapp_enquiry", max_hits=10, window_seconds=300):
        return JsonResponse(
            {"ok": False, "error": tr("contact_rate_limit", lang)},
            status=429,
        )

    form = WhatsAppEnquiryForm(payload, lang=lang)
    if not form.is_valid():
        field_errors = {k: [str(err) for err in v] for k, v in form.errors.items()}
        default_err = "कृपया आवश्यक फ़ील्ड सही से भरें।" if lang == "hi" else "Please check the required fields."
        first_error = next((errs[0] for errs in field_errors.values() if errs), default_err)
        return JsonResponse({"ok": False, "error": first_error, "errors": field_errors}, status=400)

    cd = form.cleaned_data
    phone = cd["phone"]
    requirement = cd.get("requirement") or ""
    source_url = sanitize_source_url(cd.get("source_page_url") or request.META.get("HTTP_REFERER", ""))
    source_title = cd.get("source_page_title") or ""

    # Guard rapid duplicate retry with same phone + requirement within 2 minutes
    recent_cutoff = timezone.now() - timedelta(minutes=2)
    recent_same = (
        Lead.objects.filter(
            is_deleted=False,
            enquiry_source=Lead.Source.WEBSITE_WHATSAPP,
            phone=phone,
            enquiry_type=requirement,
            created_at__gte=recent_cutoff,
        )
        .select_related("interested_service", "interested_product")
        .order_by("-id")
        .first()
    )
    if recent_same:
        wa_url = build_lead_whatsapp_redirect(recent_same, biz.whatsapp_number, biz.business_name, lang=lang)
        return JsonResponse({
            "ok": True,
            "duplicate_prevented": True,
            "lead_id": recent_same.pk,
            "lead_code": recent_same.lead_code,
            "language": recent_same.language,
            "status": recent_same.get_status_display(),
            "source": recent_same.get_enquiry_source_display(),
            "whatsapp_url": wa_url,
            "message": (
                f"आपकी पूछताछ पहले ही सेव हो चुकी है (Lead ID: {recent_same.lead_code})। व्हाट्सएप खुल रहा है..."
                if lang == "hi"
                else f"Your enquiry is already saved (Lead ID: {recent_same.lead_code}). Opening WhatsApp..."
            ),
        })

    # Store compact metadata in existing message field (no extra DB columns needed)
    meta_lines = ["Quick WhatsApp Enquiry"]
    if requirement:
        meta_lines.append(f"Requirement: {requirement}")
    if source_title:
        meta_lines.append(f"Page Title: {source_title}")
    meta_note = "\n".join(meta_lines)

    is_dup = _detect_duplicate_lead(phone, "")
    try:
        lead = Lead.objects.create(
            customer_name=cd["customer_name"],
            phone=phone,
            email="",
            city="",
            language=lang,
            customer_category=_map_customer_category(requirement),
            enquiry_type=requirement,
            interested_service=cd.get("interested_service"),
            interested_product=cd.get("interested_product"),
            required_capacity_kw=cd.get("required_capacity_kw"),
            message=meta_note,
            source_page_url=source_url,
            enquiry_source=Lead.Source.WEBSITE_WHATSAPP,
            status=Lead.Status.NEW,
            is_possible_duplicate=is_dup,
            whatsapp_submission_token=cd.get("submission_token"),
            whatsapp_clicked_at=timezone.now(),
        )
    except IntegrityError:
        if raw_token:
            existing = (
                Lead.objects.filter(is_deleted=False, whatsapp_submission_token=raw_token)
                .select_related("interested_service", "interested_product")
                .first()
            )
            if existing:
                wa_url = build_lead_whatsapp_redirect(existing, biz.whatsapp_number, biz.business_name)
                return JsonResponse({
                    "ok": True,
                    "duplicate_prevented": True,
                    "lead_id": existing.pk,
                    "lead_code": existing.lead_code,
                    "status": existing.get_status_display(),
                    "source": existing.get_enquiry_source_display(),
                    "whatsapp_url": wa_url,
                    "message": f"Enquiry already saved (Lead ID: {existing.lead_code}). Opening WhatsApp...",
                })
        return JsonResponse({"ok": False, "error": "Could not save enquiry. Please try again."}, status=500)

    context_parts = []
    if requirement:
        context_parts.append(f"Requirement: {requirement}")
    if lead.interested_product_id:
        context_parts.append(f"Product: {lead.interested_product.name}")
    if lead.interested_service_id:
        context_parts.append(f"Service: {lead.interested_service.title}")
    if lead.required_capacity_kw:
        context_parts.append(f"Capacity: {lead.required_capacity_kw} kW")
    if source_title:
        context_parts.append(f"Page Title: {source_title}")
    if source_url:
        context_parts.append(f"Page URL: {source_url}")
    desc_suffix = f" ({', '.join(context_parts)})" if context_parts else ""
    LeadActivity.objects.create(
        lead=lead,
        action="Quick WhatsApp Enquiry",
        description=(
            f"Saved via Website WhatsApp quick popup{desc_suffix}. "
            "WhatsApp redirect link generated."
        ),
    )

    _notify_enquiry_async(lead)

    wa_url = build_lead_whatsapp_redirect(lead, biz.whatsapp_number, biz.business_name, lang=lang)
    return JsonResponse({
        "ok": True,
        "lead_id": lead.pk,
        "lead_code": lead.lead_code,
        "language": lead.language,
        "status": lead.get_status_display(),
        "source": lead.get_enquiry_source_display(),
        "whatsapp_url": wa_url,
        "message": (
            f"पूछताछ सफलतापूर्वक सेव हो गई! Lead ID: {lead.lead_code}। अब व्हाट्सएप खुल रहा है।"
            if lang == "hi"
            else f"Enquiry saved successfully! Lead ID: {lead.lead_code}. WhatsApp will open next."
        ),
    }, status=201)
