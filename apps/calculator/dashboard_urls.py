from django.urls import path

from . import dashboard_views

urlpatterns = [
    path("settings/", dashboard_views.calculator_settings_view, name="calculator_settings"),
]
