from django.urls import path

from . import views

app_name = "calculator"

urlpatterns = [
    path("calculator/", views.calculator_view, name="index"),
    path("calculator/api/estimate/", views.calculator_api_view, name="api_estimate"),
]
