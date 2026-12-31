from django.urls import path

from . import dashboard_views as v

urlpatterns = [
    path("", v.lead_list_view, name="lead_list"),
    path("add/", v.lead_create_view, name="lead_create"),
    path("export/", v.lead_export_csv_view, name="lead_export"),
    path("enquiries/", v.contact_enquiry_list_view, name="contact_enquiry_list"),
    path("<int:pk>/", v.lead_detail_view, name="lead_detail"),
    path("<int:pk>/edit/", v.lead_edit_view, name="lead_edit"),
    path("<int:pk>/delete/", v.lead_delete_view, name="lead_delete"),
    path("follow-ups/<int:pk>/complete/", v.followup_complete_view, name="followup_complete"),
]
