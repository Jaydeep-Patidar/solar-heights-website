from django.urls import include, path

from . import dashboard_views

app_name = "dashboard"

urlpatterns = [
    path("", dashboard_views.dashboard_home, name="home"),
    path("settings/business/", dashboard_views.business_settings_view, name="business_settings"),
    path("settings/branding/", dashboard_views.branding_settings_view, name="branding_settings"),
    path("settings/business-types/", dashboard_views.business_type_list_view, name="business_type_list"),
    path("settings/business-types/add/", dashboard_views.business_type_create_view, name="business_type_create"),
    path("settings/business-types/<int:pk>/edit/", dashboard_views.business_type_edit_view, name="business_type_edit"),
    path("settings/business-types/<int:pk>/delete/", dashboard_views.business_type_delete_view, name="business_type_delete"),
    path("settings/modules/", dashboard_views.module_list_view, name="module_list"),
    path("settings/modules/<int:pk>/toggle/", dashboard_views.module_toggle_view, name="module_toggle"),
    path("settings/modules/<int:pk>/edit/", dashboard_views.module_edit_view, name="module_edit"),
    path("settings/homepage/", dashboard_views.homepage_section_list_view, name="homepage_sections"),
    path("settings/homepage/<int:pk>/edit/", dashboard_views.homepage_section_edit_view, name="homepage_section_edit"),
    path("settings/navigation/", dashboard_views.navigation_list_view, name="navigation_list"),
    path("settings/navigation/add/", dashboard_views.navigation_create_view, name="navigation_create"),
    path("settings/navigation/<int:pk>/edit/", dashboard_views.navigation_edit_view, name="navigation_edit"),
    path("settings/navigation/<int:pk>/delete/", dashboard_views.navigation_delete_view, name="navigation_delete"),
    path("settings/subsidy/", dashboard_views.subsidy_settings_view, name="subsidy_settings"),
    path("settings/government-resources/", dashboard_views.government_resource_list_view, name="gov_resource_list"),
    path("settings/government-resources/add/", dashboard_views.government_resource_create_view, name="gov_resource_create"),
    path("settings/government-resources/<int:pk>/edit/", dashboard_views.government_resource_edit_view, name="gov_resource_edit"),
    path("settings/government-resources/<int:pk>/toggle/", dashboard_views.government_resource_toggle_view, name="gov_resource_toggle"),
    path("settings/government-resources/<int:pk>/delete/", dashboard_views.government_resource_delete_view, name="gov_resource_delete"),
    path("settings/seo/", dashboard_views.seo_settings_view, name="seo_settings"),
    path("settings/email/", dashboard_views.email_settings_view, name="email_settings"),
    path("help/", dashboard_views.help_staff_view, name="help_staff"),
    path("help/admin/", dashboard_views.help_admin_view, name="help_admin"),
    path("help/manual.pdf", dashboard_views.help_manual_pdf_view, name="help_manual_pdf"),
    # App dashboard submodules
    path("cms/", include("apps.cms.dashboard_urls")),
    path("leads/", include("apps.leads.dashboard_urls")),
    path("calculator/", include("apps.calculator.dashboard_urls")),
    path("quotations/", include("apps.quotations.dashboard_urls")),
]
