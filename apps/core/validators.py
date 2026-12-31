import re
from django.conf import settings
from django.core.exceptions import ValidationError
from PIL import Image


ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg"}


def validate_image_file(file_obj):
    if not file_obj:
        return
    max_bytes = getattr(settings, "MAX_UPLOAD_IMAGE_SIZE_BYTES", 5 * 1024 * 1024)
    if file_obj.size > max_bytes:
        max_mb = getattr(settings, "MAX_UPLOAD_IMAGE_SIZE_MB", 5)
        raise ValidationError(f"Image size must not exceed {max_mb} MB.")

    name = (getattr(file_obj, "name", "") or "").lower()
    if "." in name:
        ext = "." + name.rsplit(".", 1)[-1]
        if ext not in ALLOWED_IMAGE_EXTENSIONS:
            raise ValidationError("Unsupported image format. Allowed: JPG, JPEG, PNG, WEBP, GIF, SVG.")

    if name.endswith(".svg"):
        return

    try:
        pos = file_obj.tell()
        file_obj.seek(0)
        with Image.open(file_obj) as img:
            img.verify()
        file_obj.seek(pos)
    except Exception:
        raise ValidationError("Uploaded file is not a valid image.")


def validate_phone_number(value: str):
    cleaned = re.sub(r"[\s\-\(\)\+]", "", value or "")
    if not cleaned.isdigit() or not (7 <= len(cleaned) <= 15):
        raise ValidationError("Enter a valid phone number (7 to 15 digits).")


def validate_indian_whatsapp_phone(value: str):
    from .utils import normalize_indian_phone

    if not normalize_indian_phone(value):
        raise ValidationError("Enter a valid 10-digit Indian mobile/WhatsApp number (starting with 6-9).")


def validate_hex_color(value: str):
    if not value:
        return
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", value.strip()):
        raise ValidationError("Enter a valid 6-digit hex color code (e.g., #0B3D5E).")
