from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.cms.models import Product, Project, Service
from apps.core.context_processors import get_modules_map
from apps.core.translations import SUPPORTED_LANGUAGES, localized_path


class BilingualSitemapMixin:
    def _expand_langs(self, items):
        return [(item, lang) for item in items for lang in SUPPORTED_LANGUAGES]

    def _base_location(self, item):
        raise NotImplementedError

    def location(self, pair):
        item, lang = pair
        return localized_path(self._base_location(item), lang)

    def lastmod(self, pair):
        item, _ = pair
        return getattr(item, "updated_at", None)


class StaticPageSitemap(BilingualSitemapMixin, Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        mods = get_modules_map()
        pages = ["core:home", "core:about", "core:privacy", "core:terms", "core:disclaimer", "core:help_customer"]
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
        return self._expand_langs(pages)

    def _base_location(self, item):
        return reverse(item)


class ServiceSitemap(BilingualSitemapMixin, Sitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        if not get_modules_map().get("services", True):
            return []
        return self._expand_langs(list(Service.objects.filter(is_published=True)))

    def _base_location(self, obj):
        return reverse("cms:service_detail", kwargs={"slug": obj.slug})


class ProductSitemap(BilingualSitemapMixin, Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        if not get_modules_map().get("products", True):
            return []
        return self._expand_langs(list(Product.objects.filter(is_published=True)))

    def _base_location(self, obj):
        return reverse("cms:product_detail", kwargs={"slug": obj.slug})


class ProjectSitemap(BilingualSitemapMixin, Sitemap):
    changefreq = "monthly"
    priority = 0.6

    def items(self):
        if not get_modules_map().get("projects", True):
            return []
        return self._expand_langs(list(Project.objects.filter(is_published=True)))

    def _base_location(self, obj):
        return reverse("cms:project_detail", kwargs={"slug": obj.slug})
