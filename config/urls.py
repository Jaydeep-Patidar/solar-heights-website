from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from apps.core.sitemaps import ProductSitemap, ProjectSitemap, ServiceSitemap, StaticPageSitemap

sitemaps = {
    "static": StaticPageSitemap,
    "services": ServiceSitemap,
    "products": ProductSitemap,
    "projects": ProjectSitemap,
}

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap"),
    path("accounts/", include("apps.accounts.urls")),
    path("dashboard/", include("apps.core.dashboard_urls")),
    path("", include("apps.quotations.urls")),
    path("", include("apps.calculator.urls")),
    path("", include("apps.leads.urls")),
    path("", include("apps.cms.urls")),
    path("", include("apps.core.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = "apps.core.views.custom_404"
handler403 = "apps.core.views.custom_403"
handler500 = "apps.core.views.custom_500"
