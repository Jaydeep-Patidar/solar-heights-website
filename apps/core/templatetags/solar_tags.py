from django import template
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
