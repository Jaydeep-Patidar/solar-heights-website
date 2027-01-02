from django.core.cache import cache

from .models import BusinessSettings, NavigationItem, WebsiteModule, WebsiteSEOSettings
from .translations import localize_nav_label, localized_path, normalize_lang, tr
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


def _build_wa_modal_i18n(lang: str) -> dict[str, str]:
    return {
        "lang": lang,
        "err_name": tr("wa_err_name", lang),
        "err_phone": tr("wa_err_phone", lang),
        "err_save": tr("wa_err_generic", lang),
        "err_network": tr("wa_err_network", lang),
        "saving": tr("wa_saving", lang),
        "continue_btn": tr("wa_submit", lang),
        "success_title": tr("wa_saved_heading", lang),
        "success_lead_label": tr("wa_saved_lead_id", lang),
        "success_redirect": tr("wa_success_redirect", lang),
        "open_now": tr("wa_open_now", lang),
        "default_business_greeting": tr("wa_default_greeting", lang),
    }


def site_context(request):
    lang = normalize_lang(getattr(request, "LANGUAGE_CODE", "en"))
    is_hi = lang == "hi"
    orig_path = getattr(request, "original_path", None) or request.path or "/"
    qs = request.GET.urlencode()
    suffix = f"?{qs}" if qs else ""

    alt_en_path = localized_path(orig_path, "en")
    alt_hi_path = localized_path(orig_path, "hi")
    alt_en_url = f"{alt_en_path}{suffix}"
    alt_hi_url = f"{alt_hi_path}{suffix}"
    canonical_rel = localized_path(orig_path, lang)
    try:
        base_host = request.build_absolute_uri("/").rstrip("/")
        canonical_url = f"{base_host}{canonical_rel}"
        alt_en_abs = f"{base_host}{localized_path(orig_path, 'en')}"
        alt_hi_abs = f"{base_host}{localized_path(orig_path, 'hi')}"
    except Exception:
        canonical_url = canonical_rel
        alt_en_abs = localized_path(orig_path, "en")
        alt_hi_abs = localized_path(orig_path, "hi")

    try:
        business = BusinessSettings.get_solo()
        seo = WebsiteSEOSettings.get_solo()
        modules_map = get_modules_map()

        raw_header_nav = NavigationItem.objects.filter(location="header", is_visible=True).order_by("display_order", "id")
        header_nav = []
        for item in raw_header_nav:
            if item.module_key and not modules_map.get(item.module_key, True):
                continue
            item.display_label = localize_nav_label(item, lang)
            item.localized_url = localized_path(item.url, lang) if is_hi else item.url
            header_nav.append(item)

        raw_footer_nav = NavigationItem.objects.filter(location="footer", is_visible=True).order_by("display_order", "id")
        footer_nav = []
        for item in raw_footer_nav:
            if item.module_key and not modules_map.get(item.module_key, True):
                continue
            item.display_label = localize_nav_label(item, lang)
            item.localized_url = localized_path(item.url, lang) if is_hi else item.url
            footer_nav.append(item)

        default_msg = (
            tr("wa_default_greeting", "hi")
            if is_hi
            else (business.whatsapp_default_message or tr("wa_default_greeting", "en"))
        )
        wa_url = build_whatsapp_url(business.whatsapp_number, default_msg)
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
        "lang": lang,
        "is_hi": is_hi,
        "alt_en_url": alt_en_url,
        "alt_hi_url": alt_hi_url,
        "alt_en_path": alt_en_path,
        "alt_hi_path": alt_hi_path,
        "canonical_rel": canonical_rel,
        "alt_en_abs": alt_en_abs,
        "alt_hi_abs": alt_hi_abs,
        "canonical_url": canonical_url,
        "wa_modal_i18n": _build_wa_modal_i18n(lang),
    }
