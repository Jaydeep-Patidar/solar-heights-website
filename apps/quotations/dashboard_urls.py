from django.urls import path

from . import dashboard_views as v

urlpatterns = [
    path("", v.quotation_list_view, name="quotation_list"),
    path("create/", v.quotation_create_view, name="quotation_create"),
    path("template/", v.quotation_template_settings_view, name="quotation_template_settings"),
    path("orders/", v.order_list_view, name="order_list"),
    path("orders/<int:pk>/", v.order_detail_view, name="order_detail"),
    path("<int:pk>/", v.quotation_detail_view, name="quotation_detail"),
    path("<int:pk>/edit/", v.quotation_edit_view, name="quotation_edit"),
    path("<int:pk>/duplicate/", v.quotation_duplicate_view, name="quotation_duplicate"),
    path("<int:pk>/pdf/", v.quotation_pdf_view, name="quotation_pdf"),
    path("<int:pk>/status/<str:new_status>/", v.quotation_status_view, name="quotation_status"),
    path("<int:pk>/email/", v.quotation_send_email_view, name="quotation_email"),
    path("<int:pk>/payment/", v.quotation_add_payment_view, name="quotation_add_payment"),
    path("<int:pk>/convert-order/", v.quotation_convert_order_view, name="quotation_convert_order"),
]
