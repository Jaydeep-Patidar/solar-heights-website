import re
from urllib.parse import quote
from django.core.mail import EmailMessage, get_connection
from django.conf import settings


def normalize_indian_phone(raw_phone: str) -> str:
    """
    Normalize an Indian mobile number to a clean 10-digit string (starting 6-9).
    Accepts formats like '9876543210', '+91 98765-43210', '09876543210', '919876543210'.
    Returns '' if the input is not a valid Indian mobile number.
    """
    digits = re.sub(r"\D", "", raw_phone or "")
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    elif len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    if len(digits) == 10 and digits[0] in "6789":
        return digits
    return ""


def normalize_whatsapp_number(raw_phone: str, default_country_code: str = "91") -> str:
    digits = re.sub(r"\D", "", raw_phone or "")
    if not digits:
        return ""
    if len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    if len(digits) == 10:
        return f"{default_country_code}{digits}"
    return digits


def build_whatsapp_url(raw_phone: str, message: str = "") -> str:
    number = normalize_whatsapp_number(raw_phone)
    if not number:
        return ""
    base = f"https://wa.me/{number}"
    if message:
        return f"{base}?text={quote(message)}"
    return base


def format_inr(amount) -> str:
    """Format numeric value in Indian numbering system (e.g., ₹1,25,000.00)."""
    try:
        val = float(amount)
    except (TypeError, ValueError):
        return "₹0.00"
    neg = val < 0
    val = abs(val)
    int_part, dec_part = f"{val:.2f}".split(".")
    if len(int_part) > 3:
        last_three = int_part[-3:]
        rest = int_part[:-3]
        groups = []
        while len(rest) > 2:
            groups.append(rest[-2:])
            rest = rest[:-2]
        if rest:
            groups.append(rest)
        int_formatted = ",".join(reversed(groups)) + "," + last_three
    else:
        int_formatted = int_part
    prefix = "-₹" if neg else "₹"
    return f"{prefix}{int_formatted}.{dec_part}"


def get_email_runtime_config():
    """Return (is_configured, connection, from_email, reason)."""
    from .models import EmailSettings

    db_cfg = EmailSettings.get_solo()
    if db_cfg.is_enabled and db_cfg.smtp_host and db_cfg.from_email:
        conn = get_connection(
            backend="django.core.mail.backends.smtp.EmailBackend",
            host=db_cfg.smtp_host,
            port=db_cfg.smtp_port,
            username=db_cfg.smtp_username,
            password=db_cfg.smtp_password,
            use_tls=db_cfg.use_tls,
            use_ssl=db_cfg.use_ssl,
            timeout=6,
            fail_silently=False,
        )
        return True, conn, db_cfg.from_email, ""

    # Fallback to environment-configured SMTP (never pretend console backend sent real mail)
    env_backend = getattr(settings, "EMAIL_BACKEND", "")
    env_host = getattr(settings, "EMAIL_HOST", "")
    if env_backend == "django.core.mail.backends.smtp.EmailBackend" and env_host:
        conn = get_connection(
            backend=env_backend,
            host=env_host,
            port=getattr(settings, "EMAIL_PORT", 587),
            username=getattr(settings, "EMAIL_HOST_USER", ""),
            password=getattr(settings, "EMAIL_HOST_PASSWORD", ""),
            use_tls=getattr(settings, "EMAIL_USE_TLS", True),
            use_ssl=getattr(settings, "EMAIL_USE_SSL", False),
            timeout=6,
            fail_silently=False,
        )
        return True, conn, getattr(settings, "DEFAULT_FROM_EMAIL", "noreply@example.com"), ""

    return False, None, "", "SMTP email is not configured. Please configure SMTP details in Admin Dashboard > Email Settings."


def send_platform_email(subject: str, body: str, to_emails: list[str], attachments=None, html_body: str = ""):
    """Attempt real SMTP delivery. Returns (success: bool, error_message: str)."""
    try:
        configured, conn, from_email, reason = get_email_runtime_config()
    except Exception as exc:
        return False, str(exc)
    if not configured:
        return False, reason
    if not to_emails:
        return False, "No recipient email address provided."
    try:
        email = EmailMessage(
            subject=subject,
            body=html_body or body,
            from_email=from_email,
            to=to_emails,
            connection=conn,
        )
        if html_body:
            email.content_subtype = "html"
        if attachments:
            for filename, content, mimetype in attachments:
                email.attach(filename, content, mimetype)
        sent = email.send(fail_silently=False)
        if sent > 0:
            return True, ""
        return False, "Email server accepted the connection but reported 0 messages sent."
    except Exception as exc:
        return False, str(exc)
