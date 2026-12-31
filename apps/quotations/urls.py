from django.urls import path

from . import views

app_name = "quotations"

urlpatterns = [
    path("q/pdf/<str:token>/", views.shared_quotation_pdf_view, name="shared_pdf"),
]
