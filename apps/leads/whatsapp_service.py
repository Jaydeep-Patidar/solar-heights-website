"""
WhatsApp enquiry message builders and future Official WhatsApp Business Platform
webhook integration interface.

IMPORTANT:
- Opening a wa.me link or clicking a WhatsApp button does NOT confirm that a
  customer actually sent or delivered a WhatsApp message.
- Actual incoming WhatsApp message status/content should ONLY be synchronized
  through an authenticated official WhatsApp Business Platform webhook endpoint.
"""
from urllib.parse import urlparse

from apps.core.utils import build_whatsapp_url


def sanitize_source_url(raw_url: str) -> str:
    """Allow only relative paths or http/https URLs, capped at 500 chars."""
    text = (raw_url or "").strip()
    if not text:
        return ""
    if text.startswith("/"):
        return text[:500]
    parsed = urlparse(text)
    if parsed.scheme in ("http", "https") and parsed.netloc:
        return text[:500]
    return ""


def _format_capacity(capacity_kw) -> str:
    if capacity_kw in (None, ""):
        return ""
    text = f"{capacity_kw}".rstrip("0").rstrip(".")
    return f"{text} kW" if text else ""


def build_whatsapp_enquiry_message(lead, business_name: str = "Solar Heights", lang: str | None = None) -> str:
    """Build the standardized Quick WhatsApp Enquiry message containing Lead ID."""
    biz = (business_name or "Solar Heights").strip()
    active_lang = (lang or getattr(lead, "language", "en") or "en").strip().lower()
    if active_lang.startswith("hi"):
        lines = [
            f"नमस्ते {biz},",
            "",
            "मैं सोलर समाधान के बारे में जानकारी लेना चाहता/चाहती हूँ।",
            "",
            f"नाम: {lead.customer_name}",
            f"मोबाइल: {lead.phone}",
        ]
        if lead.enquiry_type:
            from apps.core.translations import translate_wa_requirement
            lines.append(f"आवश्यकता: {translate_wa_requirement(lead.enquiry_type, 'hi')}")
        lines.append(f"लीड आईडी (Lead ID): {lead.lead_code or f'#{lead.pk}'}")
        lines.extend([
            "",
            "कृपया मुझसे संपर्क करें।",
        ])
        return "\n".join(lines)

    lines = [
        f"Hello {biz},",
        "",
        "I would like to enquire about solar solutions.",
        "",
        f"Name: {lead.customer_name}",
        f"Mobile: {lead.phone}",
    ]
    if lead.enquiry_type:
        lines.append(f"Requirement: {lead.enquiry_type}")
    lines.append(f"Lead ID: {lead.lead_code or f'#{lead.pk}'}")
    lines.extend([
        "",
        "Please contact me.",
    ])
    return "\n".join(lines)


def build_lead_whatsapp_redirect(lead, business_whatsapp_number: str, business_name: str = "Solar Heights", lang: str | None = None) -> str:
    """Return a wa.me URL for the business WhatsApp number with prefilled lead details."""
    msg = build_whatsapp_enquiry_message(lead, business_name=business_name, lang=lang)
    return build_whatsapp_url(business_whatsapp_number, msg)


def parse_official_whatsapp_webhook(payload: dict, signature_header: str = ""):
    """
    Placeholder interface for future official Meta WhatsApp Business Platform
    webhook integration (signature verification + incoming message parsing).

    Raises NotImplementedError until official API credentials & webhook secret
    are configured.
    """
    raise NotImplementedError(
        "Official WhatsApp Business Platform webhook integration is not yet configured."
    )
