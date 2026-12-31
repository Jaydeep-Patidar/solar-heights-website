from django.urls import path

from . import views

app_name = "leads"

urlpatterns = [
    path("contact/", views.contact_view, name="contact"),
    path("get-a-quote/", views.quote_view, name="quote"),
    path("api/whatsapp-enquiry/", views.whatsapp_enquiry_api_view, name="whatsapp_enquiry_api"),
]
