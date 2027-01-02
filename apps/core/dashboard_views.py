from django.contrib import messages
from django.core.cache import cache
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from apps.accounts.models import ActivityLog
from apps.accounts.permissions import admin_required, content_manager_required, dashboard_access_required, log_activity, super_admin_required
from apps.leads.models import FollowUp, Lead
from apps.quotations.models import Quotation, SalesOrder
from .forms import (
    BrandingSettingsForm,
    BusinessSettingsForm,
    BusinessTypeForm,
    EmailSettingsForm,
    GovernmentResourceForm,
    HomepageSectionForm,
    NavigationItemForm,
    SubsidyContentForm,
    WebsiteModuleForm,
    WebsiteSEOSettingsForm,
)
from .models import (
    BusinessSettings,
    BusinessType,
    EmailSettings,
    GovernmentResource,
    HomepageSection,
    NavigationItem,
    SubsidyAuditLog,
    SubsidyContent,
    WebsiteModule,
    WebsiteSEOSettings,
)
from .utils import send_platform_email


@dashboard_access_required
def dashboard_home(request):
    user = request.user
    leads_qs = Lead.objects.filter(is_deleted=False)
    quotes_qs = Quotation.objects.filter(is_deleted=False)
    followups_qs = FollowUp.objects.filter(is_completed=False, lead__is_deleted=False).select_related("lead", "assigned_to")

    if not user.is_admin_level and user.role == "sales_staff":
        leads_qs = leads_qs.filter(assigned_to=user)
        quotes_qs = quotes_qs.filter(created_by=user)
        followups_qs = followups_qs.filter(assigned_to=user)

    context = {
        "total_leads": leads_qs.count(),
        "new_leads": leads_qs.filter(status=Lead.Status.NEW).count(),
        "contacted_leads": leads_qs.filter(status=Lead.Status.CONTACTED).count(),
        "qualified_leads": leads_qs.filter(status=Lead.Status.QUALIFIED).count(),
        "converted_leads": leads_qs.filter(status=Lead.Status.CONVERTED).count(),
        "total_quotations": quotes_qs.count(),
        "draft_quotations": quotes_qs.filter(status=Quotation.Status.DRAFT).count(),
        "sent_quotations": quotes_qs.filter(status=Quotation.Status.SENT).count(),
        "accepted_quotations": quotes_qs.filter(status=Quotation.Status.ACCEPTED).count(),
        "rejected_quotations": quotes_qs.filter(status=Quotation.Status.REJECTED).count(),
        "total_quote_value": quotes_qs.aggregate(s=Sum("grand_total"))["s"] or 0,
        "total_orders": SalesOrder.objects.count(),
        "upcoming_followups": followups_qs.filter(due_date__gte=timezone.localdate()).order_by("due_date")[:8],
        "overdue_followups": followups_qs.filter(due_date__lt=timezone.localdate()).order_by("due_date")[:5],
        "recent_leads": leads_qs.select_related("assigned_to").order_by("-created_at")[:6],
        "recent_quotations": quotes_qs.select_related("created_by").order_by("-created_at")[:6],
        "recent_activities": ActivityLog.objects.select_related("user").order_by("-created_at")[:10] if user.is_admin_level else [],
    }
    return render(request, "dashboard/home.html", context)


@super_admin_required
def business_settings_view(request):
    instance = BusinessSettings.get_solo()
    if request.method == "POST":
        form = BusinessSettingsForm(request.POST, instance=instance)
        if form.is_valid():
            obj = form.save()
            cache.delete("singleton_BusinessSettings")
            log_activity(request.user, ActivityLog.Action.UPDATE, "settings", "Updated business settings.", obj=obj, request=request)
            messages.success(request, "Business settings updated successfully.")
            return redirect("dashboard:business_settings")
    else:
        form = BusinessSettingsForm(instance=instance)
    return render(request, "dashboard/settings/business_settings.html", {"form": form, "business": instance})


@super_admin_required
def branding_settings_view(request):
    instance = BusinessSettings.get_solo()
    if request.method == "POST":
        form = BrandingSettingsForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            obj = form.save()
            cache.delete("singleton_BusinessSettings")
            log_activity(request.user, ActivityLog.Action.UPDATE, "branding", "Updated branding & theme colors.", obj=obj, request=request)
            messages.success(request, "Branding and theme settings updated.")
            return redirect("dashboard:branding_settings")
    else:
        form = BrandingSettingsForm(instance=instance)
    return render(request, "dashboard/settings/branding_settings.html", {"form": form, "business": instance})


@super_admin_required
def business_type_list_view(request):
    items = BusinessType.objects.all()
    business = BusinessSettings.get_solo()
    return render(request, "dashboard/settings/business_type_list.html", {"items": items, "business": business})


@super_admin_required
def business_type_create_view(request):
    if request.method == "POST":
        form = BusinessTypeForm(request.POST)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.CREATE, "business_types", f"Created business type '{obj.name}'.", obj=obj, request=request)
            messages.success(request, f"Business type '{obj.name}' created.")
            return redirect("dashboard:business_type_list")
    else:
        form = BusinessTypeForm(initial={"is_custom": True})
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add Business Type", "back_url": "dashboard:business_type_list"})


@super_admin_required
def business_type_edit_view(request, pk):
    obj = get_object_or_404(BusinessType, pk=pk)
    if request.method == "POST":
        form = BusinessTypeForm(request.POST, instance=obj)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.UPDATE, "business_types", f"Updated business type '{obj.name}'.", obj=obj, request=request)
            messages.success(request, f"Business type '{obj.name}' updated.")
            return redirect("dashboard:business_type_list")
    else:
        form = BusinessTypeForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": f"Edit Business Type: {obj.name}", "back_url": "dashboard:business_type_list"})


@super_admin_required
def business_type_delete_view(request, pk):
    obj = get_object_or_404(BusinessType, pk=pk)
    if request.method == "POST":
        name = obj.name
        obj.delete()
        log_activity(request.user, ActivityLog.Action.DELETE, "business_types", f"Deleted business type '{name}'.", request=request)
        messages.success(request, f"Business type '{name}' deleted.")
        return redirect("dashboard:business_type_list")
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": f"Delete Business Type: {obj.name}", "back_url": "dashboard:business_type_list"})


@super_admin_required
def module_list_view(request):
    modules = WebsiteModule.objects.all().order_by("display_order", "label")
    return render(request, "dashboard/settings/module_list.html", {"module_items": modules})


@super_admin_required
def module_toggle_view(request, pk):
    if request.method == "POST":
        mod = get_object_or_404(WebsiteModule, pk=pk)
        mod.is_enabled = not mod.is_enabled
        mod.save()
        cache.delete("enabled_modules_map")
        state = "enabled" if mod.is_enabled else "disabled"
        log_activity(request.user, ActivityLog.Action.UPDATE, "modules", f"Module '{mod.label}' {state}.", obj=mod, request=request)
        messages.success(request, f"Module '{mod.label}' has been {state}. Existing records were preserved.")
    return redirect("dashboard:module_list")


@super_admin_required
def module_edit_view(request, pk):
    mod = get_object_or_404(WebsiteModule, pk=pk)
    if request.method == "POST":
        form = WebsiteModuleForm(request.POST, instance=mod)
        if form.is_valid():
            mod = form.save()
            cache.delete("enabled_modules_map")
            log_activity(request.user, ActivityLog.Action.UPDATE, "modules", f"Updated module '{mod.label}'.", obj=mod, request=request)
            messages.success(request, f"Module '{mod.label}' updated.")
            return redirect("dashboard:module_list")
    else:
        form = WebsiteModuleForm(instance=mod)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": f"Edit Module: {mod.label}", "back_url": "dashboard:module_list"})


@content_manager_required
def homepage_section_list_view(request):
    sections = HomepageSection.objects.all().order_by("display_order", "id")
    return render(request, "dashboard/settings/homepage_sections.html", {"sections": sections})


@content_manager_required
def homepage_section_edit_view(request, pk):
    sec = get_object_or_404(HomepageSection, pk=pk)
    if request.method == "POST":
        form = HomepageSectionForm(request.POST, instance=sec)
        if form.is_valid():
            sec = form.save()
            log_activity(request.user, ActivityLog.Action.UPDATE, "homepage", f"Updated homepage section '{sec.section_key}'.", obj=sec, request=request)
            messages.success(request, f"Homepage section '{sec.title}' updated.")
            return redirect("dashboard:homepage_sections")
    else:
        form = HomepageSectionForm(instance=sec)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": f"Edit Section: {sec.get_section_key_display()}", "back_url": "dashboard:homepage_sections"})


@admin_required
def navigation_list_view(request):
    items = NavigationItem.objects.all().order_by("location", "display_order", "id")
    return render(request, "dashboard/settings/navigation_list.html", {"items": items})


@admin_required
def navigation_create_view(request):
    if request.method == "POST":
        form = NavigationItemForm(request.POST)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.CREATE, "navigation", f"Created navigation link '{obj.label}'.", obj=obj, request=request)
            messages.success(request, f"Navigation link '{obj.label}' created.")
            return redirect("dashboard:navigation_list")
    else:
        form = NavigationItemForm()
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add Navigation Link", "back_url": "dashboard:navigation_list"})


@admin_required
def navigation_edit_view(request, pk):
    obj = get_object_or_404(NavigationItem, pk=pk)
    if request.method == "POST":
        form = NavigationItemForm(request.POST, instance=obj)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.UPDATE, "navigation", f"Updated navigation link '{obj.label}'.", obj=obj, request=request)
            messages.success(request, f"Navigation link '{obj.label}' updated.")
            return redirect("dashboard:navigation_list")
    else:
        form = NavigationItemForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": f"Edit Navigation Link: {obj.label}", "back_url": "dashboard:navigation_list"})


@admin_required
def navigation_delete_view(request, pk):
    obj = get_object_or_404(NavigationItem, pk=pk)
    if request.method == "POST":
        label = obj.label
        obj.delete()
        log_activity(request.user, ActivityLog.Action.DELETE, "navigation", f"Deleted navigation link '{label}'.", request=request)
        messages.success(request, f"Navigation link '{label}' deleted.")
        return redirect("dashboard:navigation_list")
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": f"Delete Link: {obj.label}", "back_url": "dashboard:navigation_list"})


@admin_required
def subsidy_settings_view(request):
    instance = SubsidyContent.get_solo()
    tracked_fields = [
        "scheme_name", "scheme_name_hi", "heading", "heading_hi", "scheme_status",
        "show_in_calculator", "show_in_quotations",
        "slab_1_kw_amount", "slab_2_kw_amount", "slab_3_kw_max_amount", "max_subsidy_cap",
        "eligible_categories", "eligible_system_types",
        "official_portal_label", "official_portal_label_hi", "official_portal_url",
        "is_scheme_verified", "last_verified_date",
        "vendor_registered_verified", "vendor_registration_number",
        "vendor_registration_name", "vendor_registration_name_hi",
        "vendor_discom_circle", "vendor_discom_circle_hi",
        "subtitle_hi", "overview_hi", "scheme_details_hi",
        "eligibility_criteria_hi", "required_documents_hi", "disclaimer_text_hi",
    ]
    if request.method == "POST":
        before = {f: str(getattr(instance, f, "")) for f in tracked_fields}
        form = SubsidyContentForm(request.POST, instance=instance)
        if form.is_valid():
            obj = form.save(commit=False)
            if obj.is_scheme_verified:
                obj.verified_by = request.user
            obj.save()
            cache.delete("singleton_SubsidyContent")

            after = {f: str(getattr(obj, f, "")) for f in tracked_fields}
            diff = {
                f: {"old": before[f], "new": after[f]}
                for f in tracked_fields
                if before[f] != after[f]
            }
            if diff:
                if any(k.startswith("slab_") or k == "max_subsidy_cap" for k in diff):
                    action = SubsidyAuditLog.Action.SLAB_UPDATED
                elif "vendor_registered_verified" in diff or "vendor_registration_number" in diff:
                    action = SubsidyAuditLog.Action.VENDOR_UPDATED
                elif "scheme_status" in diff:
                    action = SubsidyAuditLog.Action.STATUS_CHANGED
                elif "is_scheme_verified" in diff:
                    action = SubsidyAuditLog.Action.VERIFIED
                else:
                    action = SubsidyAuditLog.Action.UPDATED
                summary = f"Updated fields: {', '.join(diff.keys())}"
                SubsidyAuditLog.objects.create(
                    actor=request.user,
                    action=action,
                    summary=summary[:300],
                    changes_json=diff,
                )
                log_activity(request.user, ActivityLog.Action.UPDATE, "subsidy", summary, obj=obj, request=request)
            messages.success(request, "PM Surya Ghar subsidy settings saved and audit-logged.")
            return redirect("dashboard:subsidy_settings")
    else:
        form = SubsidyContentForm(instance=instance)
    audit_logs = SubsidyAuditLog.objects.select_related("actor").all()[:25]
    return render(request, "dashboard/settings/subsidy_settings.html", {
        "form": form,
        "subsidy_cfg": instance,
        "audit_logs": audit_logs,
    })


@admin_required
def government_resource_list_view(request):
    items = GovernmentResource.objects.all().order_by("display_order", "id")
    return render(request, "dashboard/settings/government_resources.html", {"items": items})


@admin_required
def government_resource_create_view(request):
    if request.method == "POST":
        form = GovernmentResourceForm(request.POST)
        if form.is_valid():
            obj = form.save()
            SubsidyAuditLog.objects.create(
                actor=request.user,
                action=SubsidyAuditLog.Action.UPDATED,
                summary=f"Added government resource: {obj.title}",
                changes_json={"url": {"old": "", "new": obj.url}},
            )
            log_activity(request.user, ActivityLog.Action.CREATE, "subsidy", f"Added government resource '{obj.title}'.", obj=obj, request=request)
            messages.success(request, f"Government resource '{obj.title}' added.")
            return redirect("dashboard:gov_resource_list")
    else:
        form = GovernmentResourceForm()
    return render(request, "dashboard/generic_form.html", {
        "form": form,
        "title": "Add Official Government Resource",
        "back_url": "dashboard:gov_resource_list",
    })


@admin_required
def government_resource_edit_view(request, pk):
    obj = get_object_or_404(GovernmentResource, pk=pk)
    if request.method == "POST":
        old_url, old_active = obj.url, obj.is_active
        form = GovernmentResourceForm(request.POST, instance=obj)
        if form.is_valid():
            obj = form.save()
            SubsidyAuditLog.objects.create(
                actor=request.user,
                action=SubsidyAuditLog.Action.UPDATED,
                summary=f"Updated government resource: {obj.title}",
                changes_json={"url": {"old": old_url, "new": obj.url}, "is_active": {"old": str(old_active), "new": str(obj.is_active)}},
            )
            log_activity(request.user, ActivityLog.Action.UPDATE, "subsidy", f"Updated government resource '{obj.title}'.", obj=obj, request=request)
            messages.success(request, f"Government resource '{obj.title}' updated.")
            return redirect("dashboard:gov_resource_list")
    else:
        form = GovernmentResourceForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {
        "form": form,
        "title": f"Edit Government Resource: {obj.title}",
        "back_url": "dashboard:gov_resource_list",
    })


@admin_required
def government_resource_toggle_view(request, pk):
    if request.method == "POST":
        obj = get_object_or_404(GovernmentResource, pk=pk)
        obj.is_active = not obj.is_active
        obj.save(update_fields=["is_active", "updated_at"])
        state = "enabled" if obj.is_active else "disabled"
        SubsidyAuditLog.objects.create(
            actor=request.user,
            action=SubsidyAuditLog.Action.UPDATED,
            summary=f"Government resource '{obj.title}' {state}.",
            changes_json={"is_active": {"old": str(not obj.is_active), "new": str(obj.is_active)}},
        )
        messages.success(request, f"'{obj.title}' {state}.")
    return redirect("dashboard:gov_resource_list")


@admin_required
def government_resource_delete_view(request, pk):
    obj = get_object_or_404(GovernmentResource, pk=pk)
    if request.method == "POST":
        title = obj.title
        obj.delete()
        SubsidyAuditLog.objects.create(
            actor=request.user,
            action=SubsidyAuditLog.Action.UPDATED,
            summary=f"Deleted government resource: {title}",
            changes_json={},
        )
        log_activity(request.user, ActivityLog.Action.DELETE, "subsidy", f"Deleted government resource '{title}'.", request=request)
        messages.success(request, f"Government resource '{title}' deleted.")
        return redirect("dashboard:gov_resource_list")
    return render(request, "dashboard/confirm_delete.html", {
        "object": obj,
        "title": f"Delete Government Resource: {obj.title}",
        "back_url": "dashboard:gov_resource_list",
    })


@dashboard_access_required
def help_staff_view(request):
    from pathlib import Path
    from django.conf import settings
    pdf_path = Path(settings.BASE_DIR) / "docs" / "COMPLETE_USER_MANUAL.pdf"
    return render(request, "dashboard/help/staff_help.html", {
        "manual_available": pdf_path.exists(),
        "manual_size_kb": round(pdf_path.stat().st_size / 1024) if pdf_path.exists() else 0,
    })


@admin_required
def help_admin_view(request):
    from pathlib import Path
    from django.conf import settings
    pdf_path = Path(settings.BASE_DIR) / "docs" / "COMPLETE_USER_MANUAL.pdf"
    return render(request, "dashboard/help/admin_help.html", {
        "manual_available": pdf_path.exists(),
        "manual_size_kb": round(pdf_path.stat().st_size / 1024) if pdf_path.exists() else 0,
    })


@dashboard_access_required
def help_manual_pdf_view(request):
    from pathlib import Path
    import re
    from django.conf import settings
    from django.http import FileResponse, Http404
    pdf_path = Path(settings.BASE_DIR) / "docs" / "COMPLETE_USER_MANUAL.pdf"
    if not pdf_path.exists():
        raise Http404("Complete User Manual PDF has not been generated yet.")
    biz = BusinessSettings.get_solo()
    safe_name = re.sub(r"[^A-Za-z0-9]+", "_", biz.business_name or "Solar_Business").strip("_") or "Solar_Business"
    log_activity(request.user, ActivityLog.Action.PDF, "help", "Downloaded Complete User Manual PDF.", request=request)
    resp = FileResponse(open(pdf_path, "rb"), content_type="application/pdf")
    resp["Content-Disposition"] = f'attachment; filename="{safe_name}_Complete_User_Manual.pdf"'
    return resp


@admin_required
def seo_settings_view(request):
    instance = WebsiteSEOSettings.get_solo()
    if request.method == "POST":
        form = WebsiteSEOSettingsForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            obj = form.save()
            cache.delete("singleton_WebsiteSEOSettings")
            log_activity(request.user, ActivityLog.Action.UPDATE, "seo", "Updated SEO settings.", obj=obj, request=request)
            messages.success(request, "SEO settings updated.")
            return redirect("dashboard:seo_settings")
    else:
        form = WebsiteSEOSettingsForm(instance=instance)
    return render(request, "dashboard/settings/seo_settings.html", {"form": form})


@super_admin_required
def email_settings_view(request):
    instance = EmailSettings.get_solo()
    if request.method == "POST":
        if "send_test" in request.POST:
            recipient = request.POST.get("test_email", "").strip()
            ok, err = send_platform_email(
                subject="Test Email from Solar Business Platform",
                body="This is a test message confirming that SMTP email settings are working correctly.",
                to_emails=[recipient] if recipient else [],
            )
            if ok:
                log_activity(request.user, ActivityLog.Action.EMAIL, "email_settings", f"Sent test email to {recipient}.", request=request)
                messages.success(request, f"Test email successfully sent to {recipient}.")
            else:
                messages.error(request, f"Test email failed: {err}")
            return redirect("dashboard:email_settings")

        form = EmailSettingsForm(request.POST, instance=instance)
        if form.is_valid():
            obj = form.save()
            cache.delete("singleton_EmailSettings")
            log_activity(request.user, ActivityLog.Action.UPDATE, "email_settings", "Updated SMTP email settings.", obj=obj, request=request)
            messages.success(request, "Email settings saved.")
            return redirect("dashboard:email_settings")
    else:
        form = EmailSettingsForm(instance=instance)
    return render(request, "dashboard/settings/email_settings.html", {"form": form, "email_cfg": instance})
