from django.urls import path

from . import views

app_name = "cms"

urlpatterns = [
    path("services/", views.service_list_view, name="service_list"),
    path("services/<slug:slug>/", views.service_detail_view, name="service_detail"),
    path("products/", views.product_list_view, name="product_list"),
    path("products/<slug:slug>/", views.product_detail_view, name="product_detail"),
    path("projects/", views.project_list_view, name="project_list"),
    path("projects/<slug:slug>/", views.project_detail_view, name="project_detail"),
]
