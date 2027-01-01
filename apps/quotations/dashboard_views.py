import json
from datetime import timedelta
from django.contrib import messages
from django.core.cache import cache
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Q, Sum
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import ActivityLog
from apps.accounts.permissions import admin_required, log_activity, sales_or_admin_required
from apps.cms.models import Product, Service
from apps.core.models import BusinessSettings, SubsidyContent, WebsiteSEOSettings
from apps.core.utils import build_whatsapp_url, format_inr, send_platform_email
from apps.leads.models import Lead, LeadActivity
from .forms import (
    QuotationForm,
    QuotationItemFormSet,
    QuotationPaymentForm,
    QuotationTemplateForm,
    SalesOrderStatusForm,
)
from .models import (
    Quotation,
    QuotationActivityLog,
    QuotationItem,
    QuotationSequence,
    QuotationTemplate,
    SalesOrder,
)
from .pdf import generate_quotation_pdf
from .services import calculate_quotation_totals, convert_quotation_to_order


def _scoped_quotations_qs(user):
    qs = Quotation.objects.filter(is_deleted=False).select_related("created_by", "lead")
    if not user.is_admin_level:
        qs = qs.filter(Q(created_by=user) | Q(lead__assigned_to=user))
    return qs


def _check_quotation_access(user, quotation: Quotation):
    if user.is_admin_level:
        return
    if quotation.created_by_id == user.id:
        return
    if quotation.lead_id and quotation.lead.assigned_to_id == user.id:
        return
    raise PermissionDenied("You do not have permission to access this quotation.")


def _catalog_json_context():
    products = list(Product.objects.select_related("category").values(
        "id", "name", "brand", "model_number", "price", "unit", "default_gst_rate", "category__name"
    ))
    for p in products:
        p["price"] = str(p["price"]) if p["price"] is not None else ""
        p["default_gst_rate"] = str(p["default_gst_rate"]) if p["default_gst_rate"] is not None else ""
    services = list(Service.objects.select_related("category").values("id", "title", "category__name", "short_description"))
    return json.dumps({"products": products, "services": services})


@sales_or_admin_required
def quotation_list_view(request):
    qs = _scoped_quotations_qs(request.user)
    summary_qs = qs

    q = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()
    sort = request.GET.get("sort", "-created_at").strip()
    if sort not in {"-created_at", "created_at", "-grand_total", "grand_total", "validity_date", "quotation_number"}:
        sort = "-created_at"

    if q:
        qs = qs.filter(Q(quotation_number__icontains=q) | Q(customer_name__icontains=q) | Q(phone__icontains=q) | Q(city__icontains=q))
    if status:
        qs = qs.filter(status=status)

    qs = qs.order_by(sort)
    paginator = Paginator(qs, 20)
    page_obj = paginator.get_page(request.GET.get("page"))

    stats = {
        "total": summary_qs.count(),
        "draft": summary_qs.filter(status=Quotation.Status.DRAFT).count(),
        "sent": summary_qs.filter(status=Quotation.Status.SENT).count(),
        "accepted": summary_qs.filter(status=Quotation.Status.ACCEPTED).count(),
        "rejected": summary_qs.filter(status=Quotation.Status.REJECTED).count(),
        "expired": summary_qs.filter(status=Quotation.Status.EXPIRED).count(),
        "total_value": summary_qs.aggregate(s=Sum("grand_total"))["s"] or 0,
    }
    return render(request, "dashboard/quotations/list.html", {
        "page_obj": page_obj,
        "stats": stats,
        "q": q,
        "status": status,
        "sort": sort,
        "statuses": Quotation.Status.choices,
    })


@sales_or_admin_required
def quotation_create_view(request):
    tpl = QuotationTemplate.get_solo()
    subsidy_cfg = SubsidyContent.get_solo()
    lead = None
    lead_id = request.GET.get("lead") or request.POST.get("lead")
    if lead_id:
        try:
            lead = Lead.objects.filter(is_deleted=False).get(pk=int(lead_id))
            if not request.user.is_admin_level and lead.assigned_to_id != request.user.id:
                raise PermissionDenied("Cannot create quotation for a lead not assigned to you.")
        except (ValueError, Lead.DoesNotExist):
            lead = None

    if request.method == "POST":
        form = QuotationForm(request.POST)
        formset = QuotationItemFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                q_obj = form.save(commit=False)
                q_obj.quotation_number = QuotationSequence.next_number(tpl)
                q_obj.created_by = request.user
                q_obj.updated_by = request.user
                if lead:
                    q_obj.lead = lead
                if not subsidy_cfg.show_in_quotations:
                    q_obj.include_pm_surya_ghar = False
                q_obj.apply_business_snapshot(template_cfg=tpl)
                q_obj.apply_subsidy_snapshot(subsidy_cfg=subsidy_cfg)
                q_obj.save()

                formset.instance = q_obj
                formset.save()
                calculate_quotation_totals(q_obj)

                QuotationActivityLog.objects.create(
                    quotation=q_obj,
                    actor=request.user,
                    action="Created",
                    description=f"Quotation {q_obj.quotation_number} created (Total: {format_inr(q_obj.grand_total)}).",
                    revision_number=q_obj.revision_number,
                )
                if q_obj.lead_id:
                    LeadActivity.objects.create(
                        lead=q_obj.lead,
                        actor=request.user,
                        action="Quotation Created",
                        description=f"Linked quotation {q_obj.quotation_number} created.",
                    )
            log_activity(request.user, ActivityLog.Action.CREATE, "quotations", f"Created quotation {q_obj.quotation_number}.", obj=q_obj, request=request)
            messages.success(request, f"Quotation {q_obj.quotation_number} created successfully.")
            return redirect("dashboard:quotation_detail", pk=q_obj.pk)
    else:
        today = timezone.localdate()
        initial = {
            "quotation_date": today,
            "validity_date": today + timedelta(days=int(tpl.default_validity_days or 15)),
            "tax_mode": tpl.default_tax_mode,
            "installation_scope": tpl.default_scope_of_work,
            "warranty_details": tpl.default_warranty_terms,
        }
        if lead:
            initial.update({
                "lead": lead.pk,
                "language": lead.language or "en",
                "customer_name": lead.customer_name,
                "phone": lead.phone,
                "email": lead.email,
                "address": lead.address,
                "city": lead.city,
                "customer_category": lead.customer_category,
                "monthly_electricity_bill": lead.monthly_electricity_bill,
                "monthly_consumption_kwh": lead.monthly_consumption_kwh,
                "system_capacity_kw": lead.required_capacity_kw,
            })
        form = QuotationForm(initial=initial)
        formset = QuotationItemFormSet(initial=[{"gst_rate": tpl.default_gst_rate, "quantity": 1, "unit": "Nos"}])

    return render(request, "dashboard/quotations/form.html", {
        "form": form,
        "formset": formset,
        "title": "Create Quotation",
        "lead": lead,
        "default_gst": str(tpl.default_gst_rate),
        "catalog_json": _catalog_json_context(),
        "subsidy_cfg": subsidy_cfg,
    })


@sales_or_admin_required
def quotation_edit_view(request, pk):
    q_obj = get_object_or_404(Quotation.objects.filter(is_deleted=False), pk=pk)
    _check_quotation_access(request.user, q_obj)

    was_issued = q_obj.status != Quotation.Status.DRAFT
    prev_subsidy_inputs = (
        q_obj.include_pm_surya_ghar,
        q_obj.system_capacity_kw,
        q_obj.customer_category,
        q_obj.system_type,
    )
    tpl = QuotationTemplate.get_solo()
    subsidy_cfg = SubsidyContent.get_solo()

    if request.method == "POST":
        form = QuotationForm(request.POST, instance=q_obj)
        formset = QuotationItemFormSet(request.POST, instance=q_obj)
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                q_obj = form.save(commit=False)
                q_obj.updated_by = request.user
                new_subsidy_inputs = (
                    q_obj.include_pm_surya_ghar,
                    q_obj.system_capacity_kw,
                    q_obj.customer_category,
                    q_obj.system_type,
                )
                # Preserve historical subsidy snapshot on issued quotations unless subsidy-relevant fields change
                if not was_issued or new_subsidy_inputs != prev_subsidy_inputs:
                    q_obj.apply_subsidy_snapshot(subsidy_cfg=subsidy_cfg)
                if was_issued:
                    q_obj.revision_number += 1
                q_obj.save()
                formset.save()
                calculate_quotation_totals(q_obj)

                note = f"Edited quotation (v{q_obj.revision_number}, Total: {format_inr(q_obj.grand_total)})."
                if was_issued:
                    note = f"Issued quotation revised to v{q_obj.revision_number} (Total: {format_inr(q_obj.grand_total)})."
                QuotationActivityLog.objects.create(
                    quotation=q_obj,
                    actor=request.user,
                    action="Revised" if was_issued else "Updated",
                    description=note,
                    revision_number=q_obj.revision_number,
                )
            log_activity(request.user, ActivityLog.Action.UPDATE, "quotations", f"Updated quotation {q_obj.quotation_number} (v{q_obj.revision_number}).", obj=q_obj, request=request)
            messages.success(request, f"Quotation {q_obj.quotation_number} updated (v{q_obj.revision_number}).")
            return redirect("dashboard:quotation_detail", pk=q_obj.pk)
    else:
        form = QuotationForm(instance=q_obj)
        formset = QuotationItemFormSet(instance=q_obj)

    return render(request, "dashboard/quotations/form.html", {
        "form": form,
        "formset": formset,
        "quotation": q_obj,
        "title": f"Edit Quotation {q_obj.quotation_number}",
        "was_issued": was_issued,
        "default_gst": str(tpl.default_gst_rate),
        "catalog_json": _catalog_json_context(),
        "subsidy_cfg": subsidy_cfg,
    })


@sales_or_admin_required
def quotation_detail_view(request, pk):
    q_obj = get_object_or_404(
        Quotation.objects.filter(is_deleted=False).select_related("lead", "created_by", "updated_by"),
        pk=pk,
    )
    _check_quotation_access(request.user, q_obj)

    token = q_obj.get_share_token()
    rel_pdf_path = reverse("quotations:shared_pdf", kwargs={"token": token})

    # Prefer configured public domain when running locally so WhatsApp creates clickable links
    host = (request.get_host() or "").split(":", 1)[0].lower()
    is_local_host = host in {"127.0.0.1", "localhost", "0.0.0.0"}
    public_base = ""
    if is_local_host:
        seo_cfg = WebsiteSEOSettings.get_solo()
        biz_cfg = BusinessSettings.get_solo()
        candidate = (seo_cfg.canonical_base_url or biz_cfg.website_url or "").strip().rstrip("/")
        if candidate.startswith(("http://", "https://")) and "127.0.0.1" not in candidate and "localhost" not in candidate:
            public_base = candidate

    if public_base:
        share_pdf_url = f"{public_base}{rel_pdf_path}"
        is_local_share_url = False
    else:
        share_pdf_url = request.build_absolute_uri(rel_pdf_path)
        is_local_share_url = is_local_host

    wa_message = (
        f"Hello {q_obj.customer_name},\n\n"
        f"Please find your solar quotation details below:\n"
        f"Quotation No: {q_obj.quotation_number}\n"
        f"Amount: {format_inr(q_obj.grand_total)}\n"
        f"Valid Until: {q_obj.validity_date.strftime('%d-%b-%Y')}\n\n"
        f"View / Download Quotation PDF:\n"
        f"{share_pdf_url}\n"
    )
    wa_share_url = build_whatsapp_url(q_obj.phone, wa_message)
    existing_order = SalesOrder.objects.filter(quotation=q_obj).first()
    payment_form = QuotationPaymentForm()
    payments = q_obj.payments.select_related("recorded_by").all()
    total_recorded_payments = payments.aggregate(s=Sum("amount"))["s"] or 0

    return render(request, "dashboard/quotations/detail.html", {
        "q": q_obj,
        "items": q_obj.items.all(),
        "taxes": q_obj.tax_breakdowns.all(),
        "payments": payments,
        "total_recorded_payments": total_recorded_payments,
        "activities": q_obj.activity_logs.select_related("actor").all(),
        "share_pdf_url": share_pdf_url,
        "is_local_share_url": is_local_share_url,
        "wa_share_url": wa_share_url,
        "existing_order": existing_order,
        "payment_form": payment_form,
    })


@sales_or_admin_required
def quotation_duplicate_view(request, pk):
    orig = get_object_or_404(Quotation.objects.filter(is_deleted=False), pk=pk)
    _check_quotation_access(request.user, orig)
    if request.method == "POST":
        tpl = QuotationTemplate.get_solo()
        with transaction.atomic():
            new_q = Quotation.objects.get(pk=orig.pk)
            new_q.pk = None
            new_q.quotation_number = QuotationSequence.next_number(tpl)
            new_q.revision_number = 1
            new_q.status = Quotation.Status.DRAFT
            new_q.quotation_date = timezone.localdate()
            new_q.validity_date = timezone.localdate() + timedelta(days=int(tpl.default_validity_days or 15))
            new_q.sent_at = None
            new_q.viewed_at = None
            new_q.accepted_at = None
            new_q.rejected_at = None
            new_q.created_by = request.user
            new_q.updated_by = request.user
            new_q.apply_business_snapshot(template_cfg=tpl)
            new_q.save()

            for item in orig.items.all():
                item.pk = None
                item.quotation = new_q
                item.save()
            calculate_quotation_totals(new_q)

            QuotationActivityLog.objects.create(
                quotation=new_q,
                actor=request.user,
                action="Duplicated",
                description=f"Duplicated from {orig.quotation_number}.",
                revision_number=1,
            )
        log_activity(request.user, ActivityLog.Action.CREATE, "quotations", f"Duplicated {orig.quotation_number} to {new_q.quotation_number}.", obj=new_q, request=request)
        messages.success(request, f"Created duplicate quotation {new_q.quotation_number}.")
        return redirect("dashboard:quotation_detail", pk=new_q.pk)
    return redirect("dashboard:quotation_detail", pk=orig.pk)


@sales_or_admin_required
def quotation_pdf_view(request, pk):
    q_obj = get_object_or_404(Quotation.objects.filter(is_deleted=False), pk=pk)
    _check_quotation_access(request.user, q_obj)
    download = request.GET.get("download") == "1"
    pdf_bytes = generate_quotation_pdf(q_obj)
    log_activity(request.user, ActivityLog.Action.PDF, "quotations", f"Generated PDF for {q_obj.quotation_number}.", obj=q_obj, request=request)
    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    disp = "attachment" if download else "inline"
    response["Content-Disposition"] = f'{disp}; filename="{q_obj.quotation_number}.pdf"'
    return response


@sales_or_admin_required
def quotation_status_view(request, pk, new_status):
    q_obj = get_object_or_404(Quotation.objects.filter(is_deleted=False), pk=pk)
    _check_quotation_access(request.user, q_obj)
    allowed = {"draft", "sent", "accepted", "rejected", "expired"}
    if request.method == "POST" and new_status in allowed:
        old_label = q_obj.get_status_display()
        q_obj.status = new_status
        now = timezone.now()
        if new_status == "sent":
            q_obj.sent_at = now
        elif new_status == "accepted":
            q_obj.accepted_at = now
        elif new_status == "rejected":
            q_obj.rejected_at = now
        q_obj.updated_by = request.user
        q_obj.save()

        QuotationActivityLog.objects.create(
            quotation=q_obj,
            actor=request.user,
            action="Status Changed",
            description=f"{old_label} -> {q_obj.get_status_display()}",
            revision_number=q_obj.revision_number,
        )
        if q_obj.lead_id and new_status == "sent":
            lead = q_obj.lead
            if lead.status in {Lead.Status.NEW, Lead.Status.CONTACTED, Lead.Status.QUALIFIED}:
                lead.status = Lead.Status.QUOTATION_SENT
                lead.save(update_fields=["status", "updated_at"])
            LeadActivity.objects.create(lead=lead, actor=request.user, action="Quotation Sent", description=f"Quotation {q_obj.quotation_number} marked as Sent.")

        log_activity(request.user, ActivityLog.Action.STATUS, "quotations", f"{q_obj.quotation_number}: {old_label} -> {q_obj.get_status_display()}", obj=q_obj, request=request)
        messages.success(request, f"Quotation marked as {q_obj.get_status_display()}.")
    return redirect("dashboard:quotation_detail", pk=q_obj.pk)


@sales_or_admin_required
def quotation_send_email_view(request, pk):
    q_obj = get_object_or_404(Quotation.objects.filter(is_deleted=False), pk=pk)
    _check_quotation_access(request.user, q_obj)
    if request.method == "POST":
        recipient = (request.POST.get("recipient_email") or q_obj.email).strip()
        if not recipient:
            messages.error(request, "No customer email address provided.")
            return redirect("dashboard:quotation_detail", pk=q_obj.pk)
        pdf_bytes = generate_quotation_pdf(q_obj)
        subject = f"Solar Quotation {q_obj.quotation_number} - {q_obj.snapshot_business_name}"
        body = (
            f"Dear {q_obj.customer_name},\n\n"
            f"Please find attached your solar quotation {q_obj.quotation_number}.\n"
            f"Total Amount: {format_inr(q_obj.grand_total)}\n"
            f"Valid Until: {q_obj.validity_date.strftime('%d-%b-%Y')}\n\n"
            f"Please feel free to contact us at {q_obj.snapshot_phone} for any questions.\n\n"
            f"Best regards,\n{q_obj.snapshot_business_name}"
        )
        ok, err = send_platform_email(
            subject=subject,
            body=body,
            to_emails=[recipient],
            attachments=[(f"{q_obj.quotation_number}.pdf", pdf_bytes, "application/pdf")],
        )
        if ok:
            if q_obj.status == Quotation.Status.DRAFT:
                q_obj.status = Quotation.Status.SENT
                q_obj.sent_at = timezone.now()
                q_obj.save(update_fields=["status", "sent_at", "updated_at"])
            QuotationActivityLog.objects.create(
                quotation=q_obj,
                actor=request.user,
                action="Email Sent",
                description=f"Quotation PDF successfully emailed to {recipient}.",
                revision_number=q_obj.revision_number,
            )
            log_activity(request.user, ActivityLog.Action.EMAIL, "quotations", f"Emailed {q_obj.quotation_number} to {recipient}.", obj=q_obj, request=request)
            messages.success(request, f"Quotation emailed successfully to {recipient}.")
        else:
            QuotationActivityLog.objects.create(
                quotation=q_obj,
                actor=request.user,
                action="Email Failed",
                description=f"Attempt to email {recipient} failed: {err}",
                revision_number=q_obj.revision_number,
            )
            messages.error(request, f"Could not send email: {err}")
    return redirect("dashboard:quotation_detail", pk=q_obj.pk)


@sales_or_admin_required
def quotation_add_payment_view(request, pk):
    q_obj = get_object_or_404(Quotation.objects.filter(is_deleted=False), pk=pk)
    _check_quotation_access(request.user, q_obj)
    if request.method == "POST":
        form = QuotationPaymentForm(request.POST)
        if form.is_valid():
            pay = form.save(commit=False)
            pay.quotation = q_obj
            pay.recorded_by = request.user
            pay.save()
            total_paid = q_obj.payments.aggregate(s=Sum("amount"))["s"] or 0
            q_obj.advance_payment = total_paid
            calculate_quotation_totals(q_obj)
            QuotationActivityLog.objects.create(
                quotation=q_obj,
                actor=request.user,
                action="Payment Recorded",
                description=f"Recorded {format_inr(pay.amount)} via {pay.get_method_display()}.",
                revision_number=q_obj.revision_number,
            )
            messages.success(request, f"Payment of {format_inr(pay.amount)} recorded.")
        else:
            err_parts = [f"{field.title()}: {errs[0]}" for field, errs in form.errors.items()]
            messages.error(request, "Could not record payment. " + " ".join(err_parts))
    return redirect("dashboard:quotation_detail", pk=q_obj.pk)


@sales_or_admin_required
def quotation_convert_order_view(request, pk):
    q_obj = get_object_or_404(Quotation.objects.filter(is_deleted=False), pk=pk)
    _check_quotation_access(request.user, q_obj)
    if request.method == "POST":
        try:
            order, created = convert_quotation_to_order(q_obj, user=request.user)
            if created:
                log_activity(request.user, ActivityLog.Action.CONVERT, "orders", f"Converted {q_obj.quotation_number} to Order {order.order_number}.", obj=order, request=request)
                messages.success(request, f"Converted to confirmed Sales Order {order.order_number}.")
            else:
                messages.info(request, f"This quotation was already converted to Order {order.order_number}.")
            return redirect("dashboard:order_detail", pk=order.pk)
        except ValueError as exc:
            messages.error(request, str(exc))
    return redirect("dashboard:quotation_detail", pk=q_obj.pk)


# ---- Sales Orders ----
@admin_required
def order_list_view(request):
    qs = SalesOrder.objects.select_related("quotation", "converted_by").all()
    q = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()
    if q:
        qs = qs.filter(Q(order_number__icontains=q) | Q(customer_name__icontains=q) | Q(phone__icontains=q))
    if status:
        qs = qs.filter(status=status)
    paginator = Paginator(qs, 20)
    return render(request, "dashboard/quotations/order_list.html", {
        "page_obj": paginator.get_page(request.GET.get("page")),
        "q": q,
        "status": status,
        "statuses": SalesOrder.Status.choices,
    })


@admin_required
def order_detail_view(request, pk):
    order = get_object_or_404(SalesOrder.objects.select_related("quotation", "converted_by"), pk=pk)
    if request.method == "POST":
        form = SalesOrderStatusForm(request.POST, instance=order)
        if form.is_valid():
            order = form.save()
            log_activity(request.user, ActivityLog.Action.STATUS, "orders", f"Updated order {order.order_number} status to {order.get_status_display()}.", obj=order, request=request)
            messages.success(request, f"Order {order.order_number} updated.")
            return redirect("dashboard:order_detail", pk=order.pk)
    else:
        form = SalesOrderStatusForm(instance=order)
    return render(request, "dashboard/quotations/order_detail.html", {
        "order": order,
        "items": order.quotation.items.all(),
        "form": form,
    })


# ---- Quotation Template Settings ----
@admin_required
def quotation_template_settings_view(request):
    instance = QuotationTemplate.get_solo()
    if request.method == "POST":
        form = QuotationTemplateForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            obj = form.save()
            cache.delete("singleton_QuotationTemplate")
            log_activity(request.user, ActivityLog.Action.UPDATE, "quotation_template", "Updated quotation template settings.", obj=obj, request=request)
            messages.success(request, "Quotation template settings updated.")
            return redirect("dashboard:quotation_template_settings")
    else:
        form = QuotationTemplateForm(instance=instance)
    return render(request, "dashboard/settings/quotation_template.html", {"form": form, "tpl": instance})
