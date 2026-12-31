from django.core.cache import cache

from .models import BusinessSettings, NavigationItem, WebsiteModule, WebsiteSEOSettings
from .utils import build_whatsapp_url


def get_modules_map() -> dict[str, bool]:
    mapping = cache.get("enabled_modules_map")
    if mapping is None:
        try:
            mapping = {m.key: m.is_enabled for m in WebsiteModule.objects.all()}
        except Exception:
            mapping = {}
        cache.set("enabled_modules_map", mapping, 120)
    return mapping


def site_context(request):
    try:
        business = BusinessSettings.get_solo()
        seo = WebsiteSEOSettings.get_solo()
        modules_map = get_modules_map()

        raw_header_nav = NavigationItem.objects.filter(location="header", is_visible=True).order_by("display_order", "id")
        header_nav = [
            item for item in raw_header_nav
            if not item.module_key or modules_map.get(item.module_key, True)
        ]

        raw_footer_nav = NavigationItem.objects.filter(location="footer", is_visible=True).order_by("display_order", "id")
        footer_nav = [
            item for item in raw_footer_nav
            if not item.module_key or modules_map.get(item.module_key, True)
        ]

        wa_url = build_whatsapp_url(business.whatsapp_number, business.whatsapp_default_message)
    except Exception:
        business = None
        seo = None
        modules_map = {}
        header_nav = []
        footer_nav = []
        wa_url = ""

    return {
        "site_settings": business,
        "site_seo": seo,
        "modules": modules_map,
        "header_nav_items": header_nav,
        "footer_nav_items": footer_nav,
        "site_whatsapp_url": wa_url,
    }
