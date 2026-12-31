from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home_view, name="home"),
    path("about/", views.about_view, name="about"),
    path("subsidy/", views.subsidy_view, name="subsidy"),
    path("testimonials/", views.testimonials_view, name="testimonials"),
    path("privacy-policy/", views.legal_page_view, {"page_type": "privacy"}, name="privacy"),
    path("terms-and-conditions/", views.legal_page_view, {"page_type": "terms"}, name="terms"),
    path("disclaimer/", views.legal_page_view, {"page_type": "disclaimer"}, name="disclaimer"),
    path("help/", views.help_customer_view, name="help_customer"),
    path("robots.txt", views.robots_txt_view, name="robots_txt"),
]
