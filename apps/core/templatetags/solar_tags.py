from django import template
from django.urls import reverse

from apps.core.translations import (
    localized_path,
    normalize_lang,
    tr as _tr,
    translate_caption,
    translate_place,
    translate_spec_key,
    translate_unit,
)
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


@register.filter(name="spec_key_loc")
def spec_key_loc_filter(key, lang="en"):
    return translate_spec_key(key, lang)


@register.filter(name="unit_loc")
def unit_loc_filter(unit, lang="en"):
    return translate_unit(unit, lang)


@register.filter(name="caption_loc")
def caption_loc_filter(caption, lang="en"):
    return translate_caption(caption, lang)


@register.filter(name="place_loc")
def place_loc_filter(name, lang="en"):
    return translate_place(name, lang)


@register.simple_tag
def missing_hi_labels(form):
    """
    Return a list of English labels for `*_hi` fields whose corresponding English
    field is populated but whose Hindi field is currently blank.
    Used inside the English-only Admin Panel to flag missing Hindi content.
    """
    if form is None or not hasattr(form, "fields"):
        return []
    missing = []
    for name, field in form.fields.items():
        if not name.endswith("_hi"):
            continue
        base_name = name[:-3]
        en_val = None
        hi_val = None
        if form.is_bound:
            hi_val = form.data.get(name, "")
            en_val = form.data.get(base_name, "")
        else:
            hi_val = form.initial.get(name) if name in form.initial else getattr(form.instance, name, "")
            en_val = form.initial.get(base_name) if base_name in form.initial else getattr(form.instance, base_name, "")
        if str(en_val or "").strip() and not str(hi_val or "").strip():
            missing.append(field.label or name)
    return missing
