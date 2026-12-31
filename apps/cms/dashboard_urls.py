from django.urls import path

from . import dashboard_views as v

urlpatterns = [
    path("services/", v.service_list_view, name="cms_service_list"),
    path("services/add/", v.service_create_view, name="cms_service_create"),
    path("services/<int:pk>/edit/", v.service_edit_view, name="cms_service_edit"),
    path("services/<int:pk>/delete/", v.service_delete_view, name="cms_service_delete"),
    path("service-categories/", v.service_category_list_view, name="cms_service_cat_list"),
    path("service-categories/add/", v.service_category_create_view, name="cms_service_cat_create"),
    path("service-categories/<int:pk>/edit/", v.service_category_edit_view, name="cms_service_cat_edit"),
    path("service-categories/<int:pk>/delete/", v.service_category_delete_view, name="cms_service_cat_delete"),

    path("product-categories/", v.product_category_list_view, name="cms_product_cat_list"),
    path("product-categories/add/", v.product_category_create_view, name="cms_product_cat_create"),
    path("product-categories/<int:pk>/edit/", v.product_category_edit_view, name="cms_product_cat_edit"),
    path("product-categories/<int:pk>/delete/", v.product_category_delete_view, name="cms_product_cat_delete"),

    path("products/", v.product_list_view, name="cms_product_list"),
    path("products/add/", v.product_create_view, name="cms_product_create"),
    path("products/<int:pk>/edit/", v.product_edit_view, name="cms_product_edit"),
    path("products/<int:pk>/images/", v.product_images_view, name="cms_product_images"),
    path("products/images/<int:pk>/delete/", v.product_image_delete_view, name="cms_product_image_delete"),
    path("products/<int:pk>/delete/", v.product_delete_view, name="cms_product_delete"),

    path("projects/", v.project_list_view, name="cms_project_list"),
    path("projects/add/", v.project_create_view, name="cms_project_create"),
    path("projects/<int:pk>/edit/", v.project_edit_view, name="cms_project_edit"),
    path("projects/<int:pk>/images/", v.project_images_view, name="cms_project_images"),
    path("projects/images/<int:pk>/delete/", v.project_image_delete_view, name="cms_project_image_delete"),
    path("projects/<int:pk>/delete/", v.project_delete_view, name="cms_project_delete"),

    path("testimonials/", v.testimonial_list_view, name="cms_testimonial_list"),
    path("testimonials/add/", v.testimonial_create_view, name="cms_testimonial_create"),
    path("testimonials/<int:pk>/edit/", v.testimonial_edit_view, name="cms_testimonial_edit"),
    path("testimonials/<int:pk>/toggle/", v.testimonial_toggle_approval_view, name="cms_testimonial_toggle"),
    path("testimonials/<int:pk>/delete/", v.testimonial_delete_view, name="cms_testimonial_delete"),

    path("faqs/", v.faq_list_view, name="cms_faq_list"),
    path("faqs/add/", v.faq_create_view, name="cms_faq_create"),
    path("faqs/<int:pk>/edit/", v.faq_edit_view, name="cms_faq_edit"),
    path("faqs/<int:pk>/delete/", v.faq_delete_view, name="cms_faq_delete"),
]
