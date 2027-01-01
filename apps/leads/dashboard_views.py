import csv
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from apps.accounts.models import ActivityLog, User
from apps.accounts.permissions import admin_required, log_activity, sales_or_admin_required
from apps.core.utils import build_whatsapp_url
from .forms import FollowUpForm, LeadAdminForm, LeadNoteForm, LeadStatusUpdateForm
from .models import ContactEnquiry, FollowUp, Lead, LeadActivity


def _scoped_leads_qs(user):
    qs = Lead.objects.filter(is_deleted=False).select_related("assigned_to", "interested_service", "interested_product")
    if not user.is_admin_level:
        qs = qs.filter(assigned_to=user)
    return qs


def _check_lead_access(user, lead: Lead):
    if user.is_admin_level:
        return
    if lead.assigned_to_id != user.id:
        raise PermissionDenied("You can only access leads assigned to you.")


@sales_or_admin_required
def lead_list_view(request):
    qs = _scoped_leads_qs(request.user)
    q = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()
    category = request.GET.get("category", "").strip()
    assigned = request.GET.get("assigned", "").strip()
    source = request.GET.get("source", "").strip()
    language = request.GET.get("language", "").strip()
    sort = request.GET.get("sort", "-created_at").strip()

    if sort not in {"-created_at", "created_at", "customer_name", "next_follow_up_date", "status"}:
        sort = "-created_at"

    if q:
        qs = qs.filter(
            Q(lead_code__icontains=q)
            | Q(customer_name__icontains=q)
            | Q(phone__icontains=q)
            | Q(email__icontains=q)
            | Q(city__icontains=q)
            | Q(message__icontains=q)
        )
    if status:
        qs = qs.filter(status=status)
    if category:
        qs = qs.filter(customer_category=category)
    if assigned and request.user.is_admin_level:
        if assigned == "unassigned":
            qs = qs.filter(assigned_to__isnull=True)
        else:
            qs = qs.filter(assigned_to_id=assigned)
    if source:
        qs = qs.filter(enquiry_source=source)
    if language in {"en", "hi"}:
        qs = qs.filter(language=language)

    qs = qs.order_by(sort)
    paginator = Paginator(qs, 20)
    page_obj = paginator.get_page(request.GET.get("page"))

    staff = User.objects.filter(is_active=True, role__in=[User.Role.SUPER_ADMIN, User.Role.ADMIN, User.Role.SALES_STAFF]) if request.user.is_admin_level else []

    return render(request, "dashboard/leads/lead_list.html", {
        "page_obj": page_obj,
        "q": q,
        "status": status,
        "category": category,
        "assigned": assigned,
        "source": source,
        "language": language,
        "sort": sort,
        "statuses": Lead.Status.choices,
        "categories": Lead.CustomerCategory.choices,
        "sources": Lead.Source.choices,
        "languages": Lead.Language.choices,
        "staff": staff,
    })


@sales_or_admin_required
def lead_create_view(request):
    if request.method == "POST":
        form = LeadAdminForm(request.POST)
        if form.is_valid():
            lead = form.save(commit=False)
            if not request.user.is_admin_level and not lead.assigned_to:
                lead.assigned_to = request.user
            dup_qs = Lead.objects.filter(is_deleted=False).filter(Q(phone=lead.phone))
            if lead.email:
                dup_qs = Lead.objects.filter(is_deleted=False).filter(Q(phone=lead.phone) | Q(email__iexact=lead.email))
            lead.is_possible_duplicate = dup_qs.exists()
            lead.save()
            LeadActivity.objects.create(
                lead=lead,
                actor=request.user,
                action="Lead Created",
                description=f"Manually added by {request.user.display_name}.",
            )
            log_activity(request.user, ActivityLog.Action.CREATE, "leads", f"Created lead '{lead.customer_name}'.", obj=lead, request=request)
            messages.success(request, f"Lead '{lead.customer_name}' created.")
            return redirect("dashboard:lead_detail", pk=lead.pk)
    else:
        initial = {"assigned_to": request.user.pk} if not request.user.is_admin_level else {}
        form = LeadAdminForm(initial=initial)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add New Lead", "back_url": "dashboard:lead_list"})


@sales_or_admin_required
def lead_detail_view(request, pk):
    lead = get_object_or_404(Lead.objects.filter(is_deleted=False).select_related("assigned_to", "interested_service", "interested_product"), pk=pk)
    _check_lead_access(request.user, lead)

    if request.method == "POST":
        action_type = request.POST.get("form_type")
        if action_type == "status":
            old_status = lead.get_status_display()
            old_assignee = lead.assigned_to
            form = LeadStatusUpdateForm(request.POST, instance=lead, allow_assign=request.user.is_admin_level)
            if form.is_valid():
                lead = form.save()
                changes = []
                if old_status != lead.get_status_display():
                    changes.append(f"Status: {old_status} -> {lead.get_status_display()}")
                if request.user.is_admin_level and old_assignee != lead.assigned_to:
                    changes.append(f"Assigned to: {lead.assigned_to.display_name if lead.assigned_to else 'Unassigned'}")
                desc = "; ".join(changes) or "Updated lead status/follow-up."
                LeadActivity.objects.create(lead=lead, actor=request.user, action="Status Updated", description=desc)
                log_activity(request.user, ActivityLog.Action.STATUS, "leads", f"Lead #{lead.pk}: {desc}", obj=lead, request=request)
                messages.success(request, "Lead updated.")
                return redirect("dashboard:lead_detail", pk=lead.pk)
        elif action_type == "note":
            nform = LeadNoteForm(request.POST)
            if nform.is_valid():
                note = nform.save(commit=False)
                note.lead = lead
                note.author = request.user
                note.save()
                LeadActivity.objects.create(lead=lead, actor=request.user, action="Note Added", description=note.note[:120])
                messages.success(request, "Internal note added.")
                return redirect("dashboard:lead_detail", pk=lead.pk)
        elif action_type == "followup":
            fform = FollowUpForm(request.POST)
            if fform.is_valid():
                fu = fform.save(commit=False)
                fu.lead = lead
                if not fu.assigned_to:
                    fu.assigned_to = lead.assigned_to or request.user
                fu.save()
                lead.next_follow_up_date = fu.due_date
                lead.save(update_fields=["next_follow_up_date", "updated_at"])
                LeadActivity.objects.create(lead=lead, actor=request.user, action="Follow-Up Scheduled", description=f"Due {fu.due_date}: {fu.remarks}")
                messages.success(request, "Follow-up scheduled.")
                return redirect("dashboard:lead_detail", pk=lead.pk)

    status_form = LeadStatusUpdateForm(instance=lead, allow_assign=request.user.is_admin_level)
    note_form = LeadNoteForm()
    followup_form = FollowUpForm(initial={"assigned_to": lead.assigned_to_id or request.user.id})

    duplicates = Lead.objects.filter(is_deleted=False).exclude(pk=lead.pk).filter(Q(phone=lead.phone))
    if lead.email:
        duplicates = Lead.objects.filter(is_deleted=False).exclude(pk=lead.pk).filter(Q(phone=lead.phone) | Q(email__iexact=lead.email))

    ref_id = lead.lead_code or f"#{lead.pk}"
    customer_wa_url = build_whatsapp_url(
        lead.phone,
        f"Hello {lead.customer_name}, following up on your solar enquiry (Lead ID: {ref_id}). How may we assist you?",
    )

    return render(request, "dashboard/leads/lead_detail.html", {
        "lead": lead,
        "customer_wa_url": customer_wa_url,
        "status_form": status_form,
        "note_form": note_form,
        "followup_form": followup_form,
        "notes": lead.notes.select_related("author").all(),
        "activities": lead.activities.select_related("actor").all(),
        "follow_ups": lead.follow_ups.select_related("assigned_to").all(),
        "quotations": lead.quotations.filter(is_deleted=False).all(),
        "duplicates": duplicates[:5],
    })


@sales_or_admin_required
def lead_edit_view(request, pk):
    lead = get_object_or_404(Lead.objects.filter(is_deleted=False), pk=pk)
    _check_lead_access(request.user, lead)
    if request.method == "POST":
        form = LeadAdminForm(request.POST, instance=lead)
        if not request.user.is_admin_level:
            form.fields["assigned_to"].disabled = True
        if form.is_valid():
            lead = form.save()
            LeadActivity.objects.create(lead=lead, actor=request.user, action="Lead Edited", description="Lead details updated.")
            log_activity(request.user, ActivityLog.Action.UPDATE, "leads", f"Edited lead '{lead.customer_name}'.", obj=lead, request=request)
            messages.success(request, "Lead updated.")
            return redirect("dashboard:lead_detail", pk=lead.pk)
    else:
        form = LeadAdminForm(instance=lead)
        if not request.user.is_admin_level:
            form.fields["assigned_to"].disabled = True
    return render(request, "dashboard/generic_form.html", {"form": form, "title": f"Edit Lead: {lead.customer_name}", "back_url": "dashboard:lead_list"})


@admin_required
def lead_delete_view(request, pk):
    lead = get_object_or_404(Lead.objects.filter(is_deleted=False), pk=pk)
    if request.method == "POST":
        lead.soft_delete()
        log_activity(request.user, ActivityLog.Action.DELETE, "leads", f"Soft-deleted lead '{lead.customer_name}'.", obj=lead, request=request)
        messages.success(request, f"Lead '{lead.customer_name}' archived.")
        return redirect("dashboard:lead_list")
    return render(request, "dashboard/confirm_delete.html", {"object": lead, "title": f"Archive Lead: {lead.customer_name}", "back_url": "dashboard:lead_list"})


@sales_or_admin_required
def followup_complete_view(request, pk):
    fu = get_object_or_404(FollowUp.objects.select_related("lead"), pk=pk)
    _check_lead_access(request.user, fu.lead)
    if request.method == "POST":
        fu.is_completed = True
        fu.completed_at = timezone.now()
        fu.save(update_fields=["is_completed", "completed_at"])
        LeadActivity.objects.create(lead=fu.lead, actor=request.user, action="Follow-Up Done", description=fu.remarks)
        messages.success(request, "Follow-up marked as completed.")
    return redirect("dashboard:lead_detail", pk=fu.lead_id)


def _csv_safe(value) -> str:
    """Prevent CSV formula injection in spreadsheet apps (Excel/Calc)."""
    text = str(value if value is not None else "")
    if text and text[0] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + text
    return text


@sales_or_admin_required
def lead_export_csv_view(request):
    qs = _scoped_leads_qs(request.user)
    status = request.GET.get("status", "").strip()
    source = request.GET.get("source", "").strip()
    language = request.GET.get("language", "").strip()
    if status:
        qs = qs.filter(status=status)
    if source:
        qs = qs.filter(enquiry_source=source)
    if language in {"en", "hi"}:
        qs = qs.filter(language=language)

    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="solar_leads.csv"'
    writer = csv.writer(response)
    writer.writerow([
        "Lead ID", "Customer Name", "Phone", "Email", "City", "Category", "Enquiry Type",
        "Language", "Monthly Bill", "Monthly kWh", "Required kW", "Interested Service", "Interested Product",
        "Requirement / Message", "Source", "Source Page URL", "Status",
        "Assigned To", "Next Follow-Up", "Created At",
    ])
    for lead in qs:
        writer.writerow([
            _csv_safe(lead.lead_code or f"#{lead.pk}"),
            _csv_safe(lead.customer_name),
            _csv_safe(lead.phone),
            _csv_safe(lead.email),
            _csv_safe(lead.city),
            _csv_safe(lead.get_customer_category_display()),
            _csv_safe(lead.enquiry_type),
            _csv_safe(lead.get_language_display()),
            lead.monthly_electricity_bill or "",
            lead.monthly_consumption_kwh or "",
            lead.required_capacity_kw or "",
            _csv_safe(lead.interested_service.title if lead.interested_service_id else ""),
            _csv_safe(lead.interested_product.name if lead.interested_product_id else ""),
            _csv_safe(lead.message),
            _csv_safe(lead.get_enquiry_source_display()),
            _csv_safe(lead.source_page_url),
            _csv_safe(lead.get_status_display()),
            _csv_safe(lead.assigned_to.display_name if lead.assigned_to else ""),
            lead.next_follow_up_date or "",
            lead.created_at.strftime("%Y-%m-%d %H:%M"),
        ])
    log_activity(request.user, ActivityLog.Action.EXPORT, "leads", "Exported leads to CSV.", request=request)
    return response


@admin_required
def contact_enquiry_list_view(request):
    qs = ContactEnquiry.objects.all()
    paginator = Paginator(qs, 25)
    return render(request, "dashboard/leads/contact_enquiries.html", {
        "page_obj": paginator.get_page(request.GET.get("page")),
    })
