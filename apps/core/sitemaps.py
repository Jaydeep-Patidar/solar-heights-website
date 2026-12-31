from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.cms.models import Product, Project, Service
from apps.core.context_processors import get_modules_map


class StaticPageSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        mods = get_modules_map()
        pages = ["core:home", "core:about", "core:privacy", "core:terms", "core:disclaimer"]
        if mods.get("services", True):
            pages.append("cms:service_list")
        if mods.get("products", True):
            pages.append("cms:product_list")
        if mods.get("projects", True):
            pages.append("cms:project_list")
        if mods.get("calculator", True):
            pages.append("calculator:index")
        if mods.get("subsidy", True):
            pages.append("core:subsidy")
        if mods.get("testimonials", True):
            pages.append("core:testimonials")
        if mods.get("contact", True):
            pages.append("leads:contact")
        if mods.get("quote", True):
            pages.append("leads:quote")
        return pages

    def location(self, item):
        return reverse(item)


class ServiceSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        if not get_modules_map().get("services", True):
            return Service.objects.none()
        return Service.objects.filter(is_published=True)

    def location(self, obj):
        return reverse("cms:service_detail", kwargs={"slug": obj.slug})

    def lastmod(self, obj):
        return obj.updated_at


class ProductSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        if not get_modules_map().get("products", True):
            return Product.objects.none()
        return Product.objects.filter(is_published=True)

    def location(self, obj):
        return reverse("cms:product_detail", kwargs={"slug": obj.slug})

    def lastmod(self, obj):
        return obj.updated_at


class ProjectSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.6

    def items(self):
        if not get_modules_map().get("projects", True):
            return Project.objects.none()
        return Project.objects.filter(is_published=True)

    def location(self, obj):
        return reverse("cms:project_detail", kwargs={"slug": obj.slug})

    def lastmod(self, obj):
        return obj.updated_at
