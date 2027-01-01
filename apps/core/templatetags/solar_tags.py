from django import template
from django.urls import reverse

from apps.core.translations import localized_path, normalize_lang, tr as _tr
from apps.core.utils import build_whatsapp_url, format_inr

register = template.Library()


@register.filter(name="inr")
def inr_filter(value):
    return format_inr(value)


@register.filter(name="whatsapp_link")
def whatsapp_link_filter(phone, message=""):
    return build_whatsapp_url(phone, message)


@register.simple_tag(takes_context=True)
def wa_contextual(context, message):
    site_settings = context.get("site_settings")
    if not site_settings:
        return ""
    return build_whatsapp_url(site_settings.whatsapp_number, message)


@register.simple_tag(takes_context=True)
def tr(context, key, default=""):
    lang = context.get("lang") or "en"
    return _tr(key, lang, default if default != "" else None)


@register.simple_tag(takes_context=True)
def lurl(context, path_or_name, *args, **kwargs):
    """
    Build a language-aware public URL.
    Accepts either a path (starting with '/') or a Django URL name.
    When lang == 'hi', prefixes with '/hi'; when 'en', keeps clean path
    (or preserves /en prefix when the current request is explicitly under /en/).
    """
    if isinstance(path_or_name, str) and path_or_name.startswith("/"):
        raw_path = path_or_name
    else:
        try:
            raw_path = reverse(path_or_name, args=args, kwargs=kwargs)
        except Exception:
            raw_path = str(path_or_name)

    lang = normalize_lang(context.get("lang") or "en")
    request = context.get("request")
    explicit_prefix = bool(getattr(request, "has_lang_prefix", False)) if request else False
    if lang == "hi":
        return localized_path(raw_path, "hi")
    if explicit_prefix:
        return localized_path(raw_path, "en")
    return raw_path


@register.filter(name="loc")
def loc_filter(obj, field_name):
    """Return `<field_name>_hi` when active language is Hindi and populated, else `<field_name>`."""
    if obj is None:
        return ""
    return getattr(obj, field_name, "") or ""


@register.simple_tag(takes_context=True)
def loc_field(context, obj, field_name):
    """Return `<field_name>_hi` if lang=='hi' and non-empty, otherwise fall back to `<field_name>`."""
    if obj is None:
        return ""
    lang = normalize_lang(context.get("lang") or "en")
    if lang == "hi":
        hi_val = getattr(obj, f"{field_name}_hi", "")
        if hi_val and str(hi_val).strip():
            return hi_val
    return getattr(obj, field_name, "") or ""


@register.filter(name="get_item")
def get_item(mapping, key):
    if isinstance(mapping, dict):
        return mapping.get(key)
    return None


@register.filter(name="split_lines")
def split_lines(value):
    if not value:
        return []
    return [line.strip() for line in str(value).splitlines() if line.strip()]


@register.filter(name="pipe_parts")
def pipe_parts(value):
    """Split 'Title | Description' into a 2-tuple."""
    text = str(value or "")
    if "|" in text:
        head, tail = text.split("|", 1)
        return (head.strip(), tail.strip())
    return (text.strip(), "")
