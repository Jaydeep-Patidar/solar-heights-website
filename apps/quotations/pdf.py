import base64
import io
import logging
import mimetypes
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from django.core.files.storage import default_storage
from django.template.loader import render_to_string
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image as RLImage,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from apps.core.utils import format_inr

logger = logging.getLogger(__name__)


_FONTS_REGISTERED = False
_DEVA_FONTS_REGISTERED = False
FONT_REGULAR = "Helvetica"
FONT_BOLD = "Helvetica-Bold"
DEVA_FONT_REGULAR = None
DEVA_FONT_BOLD = None


_PDF_LABELS = {
    "en": {
        "doc_title": "QUOTATION",
        "no": "No",
        "revision": "Revision",
        "date": "Date",
        "valid_until": "Valid Until",
        "status": "Status",
        "prepared_for": "Prepared For",
        "phone": "Ph",
        "email": "Email",
        "system_overview": "Proposed System Overview",
        "capacity": "Capacity",
        "system_type": "System Type",
        "panels": "Panels",
        "inverter": "Inverter",
        "est_gen": "Est. Generation",
        "pricing_mode": "Pricing Mode",
        "tax_inclusive": "Tax Inclusive",
        "tax_exclusive": "Tax Exclusive",
        "th_item": "Item / Service",
        "th_specs": "Specs / Description",
        "th_qty": "Qty",
        "th_price": "Unit Price",
        "th_disc": "Disc.",
        "th_gst": "GST",
        "th_amt": "Amount",
        "no_items": "No line items added.",
        "gst_summary": "GST Summary",
        "no_gst": "No GST applied / 0%.",
        "cust_notes": "Customer Notes",
        "subtotal": "Subtotal (Gross)",
        "item_disc": "Item Discounts",
        "add_disc": "Additional Discount",
        "taxable": "Taxable Amount",
        "total_gst": "Total GST",
        "add_charges": "Additional Charges",
        "transport": "Transportation Charges",
        "grand_total": "Grand Total",
        "advance": "Advance Payment",
        "balance": "Remaining Balance",
        "sub_heading": "Optional Subsidy Information (Separate Estimate)",
        "sub_status": "Scheme Status (at quotation issue)",
        "sub_rates": "Configured Slab Rates",
        "sub_not_elig": "Estimated PM Surya Ghar CFA: Not Eligible",
        "sub_est": "Estimated PM Surya Ghar CFA (Estimate Only)",
        "sub_elig_note": "Eligibility Note",
        "sub_vendor": "Verified Vendor Registration",
        "sub_portal": "Official Portal",
        "sub_important": (
            "Important: Estimated subsidy is NOT deducted from the quotation total, advance, "
            "remaining balance, or customer payable amount. Payable amount remains independent of subsidy."
        ),
        "scope": "Scope of Work",
        "payment_terms": "Payment Terms",
        "timeline": "Installation Timeline",
        "warranty": "Warranty Terms",
        "tech_notes": "Technical Notes",
        "terms": "Terms & Conditions",
        "cust_accept": "Customer Acceptance",
        "sig_date": "Signature & Date",
        "auth_sig": "Authorized Signatory",
        "page": "Page",
        "web": "Web",
        "tax": "Tax",
        "per_month": "month",
        "for_biz": "For",
    },
    "hi": {
        "doc_title": "कोटेशन (QUOTATION)",
        "no": "क्रमांक",
        "revision": "संस्करण",
        "date": "दिनांक",
        "valid_until": "वैधता तिथि",
        "status": "स्थिति",
        "prepared_for": "ग्राहक विवरण",
        "phone": "फ़ोन",
        "email": "ईमेल",
        "system_overview": "प्रस्तावित सोलर सिस्टम विवरण",
        "capacity": "क्षमता",
        "system_type": "सिस्टम प्रकार",
        "panels": "पैनल",
        "inverter": "इन्वर्टर",
        "est_gen": "अनुमानित उत्पादन",
        "pricing_mode": "कर प्रणाली",
        "tax_inclusive": "GST सहित",
        "tax_exclusive": "GST अतिरिक्त",
        "th_item": "उत्पाद / सेवा",
        "th_specs": "विवरण",
        "th_qty": "मात्रा",
        "th_price": "दर",
        "th_disc": "छूट",
        "th_gst": "GST",
        "th_amt": "राशि",
        "no_items": "कोई आइटम नहीं जोड़ा गया।",
        "gst_summary": "GST सारांश",
        "no_gst": "कोई GST लागू नहीं / 0%।",
        "cust_notes": "ग्राहक टिप्पणी",
        "subtotal": "उप-योग (कुल)",
        "item_disc": "आइटम छूट",
        "add_disc": "अतिरिक्त छूट",
        "taxable": "कर-योग्य राशि",
        "total_gst": "कुल GST",
        "add_charges": "अतिरिक्त शुल्क",
        "transport": "परिवहन शुल्क",
        "grand_total": "कुल देय राशि",
        "advance": "अग्रिम भुगतान",
        "balance": "शेष राशि",
        "sub_heading": "वैकल्पिक सब्सिडी जानकारी (अलग अनुमान)",
        "sub_status": "योजना स्थिति (कोटेशन जारी होने पर)",
        "sub_rates": "निर्धारित सब्सिडी स्लैब",
        "sub_not_elig": "अनुमानित पीएम सूर्य घर सब्सिडी: पात्र नहीं",
        "sub_est": "अनुमानित पीएम सूर्य घर सब्सिडी (केवल अनुमान)",
        "sub_elig_note": "पात्रता टिप्पणी",
        "sub_vendor": "सत्यापित वेंडर पंजीकरण",
        "sub_portal": "आधिकारिक पोर्टल",
        "sub_important": (
            "महत्वपूर्ण: अनुमानित सब्सिडी को कुल कोटेशन राशि, अग्रिम भुगतान या शेष देय राशि से "
            "नहीं घटाया गया है। देय राशि सब्सिडी से पूरी तरह स्वतंत्र है।"
        ),
        "scope": "कार्य क्षेत्र",
        "payment_terms": "भुगतान शर्तें",
        "timeline": "इंस्टॉलेशन समयसीमा",
        "warranty": "वारंटी शर्तें",
        "tech_notes": "तकनीकी टिप्पणियाँ",
        "terms": "नियम एवं शर्तें",
        "cust_accept": "ग्राहक स्वीकृति",
        "sig_date": "हस्ताक्षर एवं दिनांक",
        "auth_sig": "अधिकृत हस्ताक्षरकर्ता",
        "page": "पृष्ठ",
        "web": "वेबसाइट",
        "tax": "कर",
        "per_month": "माह",
        "for_biz": "वास्ते",
    },
}

_HI_STATUS = {
    "draft": "ड्राफ्ट",
    "sent": "भेजा गया",
    "viewed": "देखा गया",
    "accepted": "स्वीकृत",
    "rejected": "अस्वीकृत",
    "expired": "समाप्त",
}
_HI_CATEGORY = {
    "residential": "घरेलू",
    "commercial": "व्यावसायिक",
    "industrial": "औद्योगिक",
    "agricultural": "कृषि",
    "other": "अन्य",
}
_HI_SYSTEM_TYPE = {
    "on_grid": "ऑन-ग्रिड",
    "off_grid": "ऑफ-ग्रिड",
    "hybrid": "हाइब्रिड",
    "other": "अन्य",
}
_HI_SCHEME_STATUS = {
    "Applications Open": "आवेदन खुले हैं",
    "Temporarily Paused": "अस्थायी रूप से रुका हुआ",
    "Limited Slots": "सीमित स्लॉट",
    "Updates Pending": "अपडेट लंबित",
}


def _storage_image_data_uri(storage_name: str) -> str:
    """Load an image from Django storage as a base64 data URI for offline HTML->PDF."""
    if not storage_name:
        return ""
    try:
        if not default_storage.exists(storage_name):
            return ""
        with default_storage.open(storage_name, "rb") as f:
            raw = f.read()
        mime, _ = mimetypes.guess_type(storage_name)
        mime = mime or "image/png"
        b64 = base64.b64encode(raw).decode("ascii")
        return f"data:{mime};base64,{b64}"
    except Exception:
        return ""


def _find_chromium_binary() -> str | None:
    """Locate Chrome / Edge / Chromium binary for HarfBuzz-shaped Devanagari PDF export."""
    env_bin = (os.environ.get("CHROME_PATH") or os.environ.get("CHROMIUM_PATH") or "").strip()
    if env_bin and os.path.exists(env_bin):
        return env_bin
    for name in ("google-chrome", "chromium", "chromium-browser", "msedge"):
        found = shutil.which(name)
        if found:
            return found
    win_candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for path in win_candidates:
        if os.path.exists(path):
            return path
    return None


def _render_html_to_pdf_bytes(html_content: str) -> bytes | None:
    """Render HTML to PDF with proper Indic/Devanagari shaping via Chromium or WeasyPrint."""
    chrome_bin = _find_chromium_binary()
    if chrome_bin:
        try:
            with tempfile.TemporaryDirectory() as tmpdir:
                html_path = Path(tmpdir) / "quotation.html"
                pdf_path = Path(tmpdir) / "quotation.pdf"
                html_path.write_text(html_content, encoding="utf-8")
                cmd = [
                    chrome_bin,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--disable-dev-shm-usage",
                    "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}",
                    html_path.as_uri(),
                ]
                res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                if res.returncode == 0 and pdf_path.exists() and pdf_path.stat().st_size > 1000:
                    return pdf_path.read_bytes()
        except Exception:
            logger.exception("Chromium headless PDF rendering failed; falling back")

    try:
        from weasyprint import HTML  # type: ignore

        return HTML(string=html_content).write_pdf()
    except Exception:
        return None


def _render_hindi_quotation_pdf_html(quotation) -> bytes | None:
    """Build a properly shaped Hindi A4 PDF using HTML->PDF (Chromium / WeasyPrint)."""
    L = _PDF_LABELS["hi"]
    items_ctx = []
    for item in quotation.items.all():
        meta = " | ".join(p for p in [item.brand, item.model_number] if p)
        items_ctx.append({
            "item_name": item.item_name,
            "meta": meta,
            "desc": item.description or item.category or "-",
            "qty": f"{item.quantity:g} {item.unit}",
            "unit_price": format_inr(item.unit_price),
            "discount": format_inr(item.discount_amount) if item.discount_amount else "-",
            "gst_rate": f"{item.gst_rate:.1f}%" if item.gst_rate else "0%",
            "gst_amt": format_inr(item.gst_amount) if item.gst_rate else "",
            "line_total": format_inr(item.line_total),
        })

    tax_rows = [
        {
            "tax_name": tb.tax_name,
            "taxable": format_inr(tb.taxable_amount),
            "tax": format_inr(tb.tax_amount),
        }
        for tb in quotation.tax_breakdowns.all()
    ]

    show_subsidy = bool(quotation.include_pm_surya_ghar or quotation.subsidy_estimate_amount)
    subsidy_ctx = {}
    if show_subsidy:
        ver_txt = (
            f"{quotation.snapshot_subsidy_verified_date.strftime('%d-%b-%Y')} को सत्यापित"
            if quotation.snapshot_subsidy_verified and quotation.snapshot_subsidy_verified_date
            else ("एडमिन द्वारा सत्यापित" if quotation.snapshot_subsidy_verified else "एडमिन सत्यापन लंबित")
        )
        raw_status = quotation.snapshot_subsidy_scheme_status or ""
        disc_note = quotation.subsidy_estimate_note or (
            "वास्तविक सब्सिडी ग्राहक की पात्रता, वर्तमान योजना नियमों, आधिकारिक वेंडर आवश्यकताओं, "
            "DISCOM स्वीकृति और सरकारी अनुमोदन पर निर्भर करती है। यह केवल अनुमान है, गारंटी नहीं।"
        )
        subsidy_ctx = {
            "scheme_name": quotation.snapshot_subsidy_scheme_name or "पीएम सूर्य घर: मुफ्त बिजली योजना",
            "status": _HI_SCHEME_STATUS.get(raw_status, raw_status),
            "verified_txt": ver_txt,
            "rates": quotation.snapshot_subsidy_rate_summary,
            "eligible": bool(quotation.snapshot_subsidy_eligible and quotation.subsidy_estimate_amount is not None),
            "amount": format_inr(quotation.subsidy_estimate_amount) if quotation.subsidy_estimate_amount is not None else format_inr(0),
            "zero": format_inr(0),
            "note": quotation.snapshot_subsidy_eligibility_note,
            "vendor": quotation.snapshot_vendor_registration_number if quotation.snapshot_vendor_registered_verified else "",
            "portal_url": quotation.snapshot_subsidy_source_url or "https://pmsuryaghar.gov.in",
            "disclaimer": disc_note,
        }

    term_blocks = []
    if quotation.installation_scope:
        term_blocks.append((L["scope"], quotation.installation_scope.replace("\r\n", "\n").strip()))
    if quotation.snapshot_payment_terms:
        term_blocks.append((L["payment_terms"], quotation.snapshot_payment_terms.replace("\r\n", "\n").strip()))
    if quotation.snapshot_installation_timeline:
        term_blocks.append((L["timeline"], quotation.snapshot_installation_timeline.replace("\r\n", "\n").strip()))
    if quotation.warranty_details or quotation.snapshot_warranty_terms:
        term_blocks.append((L["warranty"], (quotation.warranty_details or quotation.snapshot_warranty_terms).replace("\r\n", "\n").strip()))
    if quotation.technical_notes:
        term_blocks.append((L["tech_notes"], quotation.technical_notes.replace("\r\n", "\n").strip()))
    if quotation.snapshot_terms_and_conditions:
        term_blocks.append((L["terms"], quotation.snapshot_terms_and_conditions.replace("\r\n", "\n").strip()))

    footer_text = quotation.snapshot_footer_text or "हमारे सोलर ऊर्जा समाधान पर विचार करने के लिए धन्यवाद।"
    raw_sig_title = (quotation.snapshot_signatory_title or "").strip()
    sig_title = L["auth_sig"] if (not raw_sig_title or raw_sig_title == "Authorized Signatory") else raw_sig_title
    html = render_to_string("dashboard/quotations/pdf_document.html", {
        "doc_lang": "hi",
        "q": quotation,
        "L": L,
        "sig_title": sig_title,
        "status_label": _HI_STATUS.get(quotation.status, quotation.get_status_display()),
        "category_label": _HI_CATEGORY.get(quotation.customer_category, quotation.get_customer_category_display()),
        "system_type_label": _HI_SYSTEM_TYPE.get(quotation.system_type, quotation.get_system_type_display()),
        "customer_address": ", ".join(p for p in [quotation.address, quotation.city] if p),
        "logo_data_uri": _storage_image_data_uri(quotation.snapshot_logo_name),
        "sig_data_uri": _storage_image_data_uri(quotation.snapshot_signature_name),
        "items": items_ctx,
        "tax_rows": tax_rows,
        "fin": {
            "subtotal": format_inr(quotation.subtotal),
            "item_disc": format_inr(quotation.item_discount_total) if quotation.item_discount_total > 0 else "",
            "add_disc": format_inr(quotation.additional_discount) if quotation.additional_discount > 0 else "",
            "taxable": format_inr(quotation.taxable_amount),
            "total_gst": format_inr(quotation.gst_total),
            "add_charges": format_inr(quotation.additional_charges) if quotation.additional_charges > 0 else "",
            "transport": format_inr(quotation.transportation_charges) if quotation.transportation_charges > 0 else "",
            "grand_total": format_inr(quotation.grand_total),
            "has_advance": quotation.advance_payment > 0,
            "advance": format_inr(quotation.advance_payment),
            "balance": format_inr(quotation.remaining_balance),
        },
        "show_subsidy": show_subsidy,
        "subsidy": subsidy_ctx,
        "term_blocks": term_blocks,
        "footer_text": footer_text,
    })
    return _render_html_to_pdf_bytes(html)


def _register_devanagari_fonts():
    """Register a Unicode Devanagari font (Windows Nirmala.ttc or Linux NotoSansDevanagari)."""
    global _DEVA_FONTS_REGISTERED, DEVA_FONT_REGULAR, DEVA_FONT_BOLD
    if _DEVA_FONTS_REGISTERED:
        return
    deva_candidates = [
        # Bundled inside repo (guaranteed on Render Free Linux + Windows)
        (
            str(Path(__file__).resolve().parent.parent.parent / "static" / "fonts" / "NotoSansDevanagari-Regular.ttf"),
            str(Path(__file__).resolve().parent.parent.parent / "static" / "fonts" / "NotoSansDevanagari-Bold.ttf"),
            None,
            None,
        ),
        # Linux / Render
        ("/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf", "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf", None, None),
        ("/usr/share/fonts/opentype/noto/NotoSansDevanagari-Regular.otf", "/usr/share/fonts/opentype/noto/NotoSansDevanagari-Bold.otf", None, None),
        # Windows TTC (Nirmala UI supports Devanagari + ₹ + Latin)
        (r"C:\Windows\Fonts\Nirmala.ttc", r"C:\Windows\Fonts\Nirmala.ttc", 0, 1),
        (r"C:\Windows\Fonts\mangal.ttf", r"C:\Windows\Fonts\mangalb.ttf", None, None),
    ]
    for reg_path, bold_path, reg_idx, bold_idx in deva_candidates:
        if os.path.exists(reg_path) and os.path.exists(bold_path):
            try:
                if reg_idx is not None:
                    pdfmetrics.registerFont(TTFont("SolarDeva", reg_path, subfontIndex=reg_idx))
                    pdfmetrics.registerFont(TTFont("SolarDeva-Bold", bold_path, subfontIndex=bold_idx))
                else:
                    pdfmetrics.registerFont(TTFont("SolarDeva", reg_path))
                    pdfmetrics.registerFont(TTFont("SolarDeva-Bold", bold_path))
                DEVA_FONT_REGULAR = "SolarDeva"
                DEVA_FONT_BOLD = "SolarDeva-Bold"
                break
            except Exception:
                continue
    _DEVA_FONTS_REGISTERED = True


def _register_unicode_fonts():
    """Register Unicode TTF fonts (supporting ₹ and Indian scripts) when available."""
    global _FONTS_REGISTERED, FONT_REGULAR, FONT_BOLD
    if _FONTS_REGISTERED:
        return

    candidates = [
        # Linux / Render (DejaVu / Noto)
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        ("/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf", "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"),
        # Windows (Arial Unicode / Segoe UI / Arial)
        (r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\arialbd.ttf"),
        (r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\segoeuib.ttf"),
        (r"C:\Windows\Fonts\calibri.ttf", r"C:\Windows\Fonts\calibrib.ttf"),
    ]
    for reg_path, bold_path in candidates:
        if os.path.exists(reg_path) and os.path.exists(bold_path):
            try:
                pdfmetrics.registerFont(TTFont("SolarSans", reg_path))
                pdfmetrics.registerFont(TTFont("SolarSans-Bold", bold_path))
                FONT_REGULAR = "SolarSans"
                FONT_BOLD = "SolarSans-Bold"
                break
            except Exception:
                continue
    _FONTS_REGISTERED = True


def _load_storage_image(storage_name: str, max_width_mm: float, max_height_mm: float):
    """Safely load an image from Django storage preserving aspect ratio."""
    if not storage_name:
        return None
    try:
        if not default_storage.exists(storage_name):
            return None
        with default_storage.open(storage_name, "rb") as f:
            raw = f.read()
        bio = io.BytesIO(raw)
        with PILImage.open(bio) as pil_img:
            w, h = pil_img.size
            if w <= 0 or h <= 0:
                return None
            aspect = w / float(h)
        target_w = max_width_mm * mm
        target_h = target_w / aspect
        max_h = max_height_mm * mm
        if target_h > max_h:
            target_h = max_h
            target_w = target_h * aspect
        return RLImage(io.BytesIO(raw), width=target_w, height=target_h)
    except Exception:
        return None


def _safe_inr(amount) -> str:
    txt = format_inr(amount)
    if FONT_REGULAR == "Helvetica":
        return txt.replace("₹", "INR ")
    return txt


def _esc(text) -> str:
    if text is None:
        return ""
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def generate_quotation_pdf(quotation) -> bytes:
    """Render a professional multi-page A4 quotation PDF using historical snapshot fields."""
    is_hi = (getattr(quotation, "language", "en") or "en").strip().lower().startswith("hi")
    # For Hindi quotations:
    # 1) Prefer pure-Python fpdf2 + uharfbuzz + bundled NotoSansDevanagari TTF
    #    (works identically on Windows AND Render Free Linux — ZERO boxes / ZERO apt-get!).
    # 2) Fallback to HTML->PDF (Chromium/Edge/WeasyPrint) if available.
    # 3) Last-resort fallback to ReportLab with bundled Devanagari TTF.
    if is_hi:
        try:
            from .pdf_hindi import render_hindi_quotation_pdf_fpdf

            return render_hindi_quotation_pdf_fpdf(
                quotation,
                labels=_PDF_LABELS["hi"],
                hi_status=_HI_STATUS,
                hi_category=_HI_CATEGORY,
                hi_system_type=_HI_SYSTEM_TYPE,
                hi_scheme_status=_HI_SCHEME_STATUS,
            )
        except Exception:
            logger.exception("fpdf2 Hindi PDF rendering failed for quotation %s; falling back", quotation.quotation_number)
        shaped_bytes = _render_hindi_quotation_pdf_html(quotation)
        if shaped_bytes:
            return shaped_bytes

    _register_unicode_fonts()
    if is_hi:
        _register_devanagari_fonts()
    L = _PDF_LABELS["hi" if is_hi else "en"]
    active_regular = (DEVA_FONT_REGULAR if (is_hi and DEVA_FONT_REGULAR) else FONT_REGULAR)
    active_bold = (DEVA_FONT_BOLD if (is_hi and DEVA_FONT_BOLD) else FONT_BOLD)

    buffer = io.BytesIO()
    margin = 14 * mm
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=14 * mm,
        bottomMargin=18 * mm,
        title=f"Quotation {quotation.quotation_number}",
        author=quotation.snapshot_business_name or "Solar Business",
    )

    page_w = A4[0] - 2 * margin
    primary_hex = colors.HexColor("#0B3D5E")
    accent_hex = colors.HexColor("#F4B400")
    muted_hex = colors.HexColor("#4B5563")
    light_bg = colors.HexColor("#F3F6F9")
    border_col = colors.HexColor("#D1D5DB")

    styles = getSampleStyleSheet()
    s_normal = ParagraphStyle("SN", parent=styles["Normal"], fontName=active_regular, fontSize=8.5, leading=11.8, textColor=colors.HexColor("#1F2937"))
    s_muted = ParagraphStyle("SM", parent=s_normal, fontSize=7.5, leading=10.5, textColor=muted_hex)
    s_bold = ParagraphStyle("SB", parent=s_normal, fontName=active_bold)
    s_title = ParagraphStyle("ST", parent=s_bold, fontSize=16, leading=20, textColor=primary_hex)
    s_doc_label = ParagraphStyle("SDL", parent=s_bold, fontSize=14, leading=18, textColor=primary_hex, alignment=2)
    s_sec = ParagraphStyle("SSEC", parent=s_bold, fontSize=9.5, leading=12.5, textColor=primary_hex, spaceBefore=6, spaceAfter=3)
    s_th = ParagraphStyle("STH", parent=s_bold, fontSize=7.5, leading=9.5, textColor=colors.white)
    s_th_r = ParagraphStyle("STHR", parent=s_th, alignment=2)
    s_td = ParagraphStyle("STD", parent=s_normal, fontSize=7.5, leading=10)
    s_td_r = ParagraphStyle("STDR", parent=s_td, alignment=2)

    story = []

    # ---- HEADER ----
    logo_img = _load_storage_image(quotation.snapshot_logo_name, 38, 18)
    biz_lines = [f"<font size='13' color='#0B3D5E'><b>{_esc(quotation.snapshot_business_name or '[BUSINESS NAME]')}</b></font>"]
    if quotation.snapshot_address:
        biz_lines.append(_esc(quotation.snapshot_address).replace("\n", "<br/>"))
    contact_parts = []
    if quotation.snapshot_phone:
        contact_parts.append(f"Ph: {_esc(quotation.snapshot_phone)}")
    if quotation.snapshot_email:
        contact_parts.append(f"Email: {_esc(quotation.snapshot_email)}")
    if contact_parts:
        biz_lines.append(" | ".join(contact_parts))
    if quotation.snapshot_website:
        biz_lines.append(f"Web: {_esc(quotation.snapshot_website)}")
    if quotation.snapshot_gstin:
        biz_lines.append(f"<b>GSTIN:</b> {_esc(quotation.snapshot_gstin)}")

    left_cell = []
    if logo_img:
        left_cell.append(logo_img)
        left_cell.append(Spacer(1, 2 * mm))
    left_cell.append(Paragraph("<br/>".join(biz_lines), s_normal))

    right_lines = [
        f"<font size='13' color='#0B3D5E'><b>{L['doc_title']}</b></font>",
        f"<b>{L['no']}:</b> {_esc(quotation.quotation_number)}",
        f"<b>{L['revision']}:</b> v{quotation.revision_number}",
        f"<b>{L['date']}:</b> {quotation.quotation_date.strftime('%d-%b-%Y')}",
        f"<b>{L['valid_until']}:</b> {quotation.validity_date.strftime('%d-%b-%Y')}",
        f"<b>{L['status']}:</b> {_esc(quotation.get_status_display())}",
    ]
    right_cell = Paragraph("<br/>".join(right_lines), ParagraphStyle("RH", parent=s_normal, alignment=2, leading=12.5))

    hdr_table = Table([[left_cell, right_cell]], colWidths=[page_w * 0.63, page_w * 0.37])
    hdr_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, 0), 2, accent_hex),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
    ]))
    story.append(hdr_table)
    story.append(Spacer(1, 5 * mm))

    # ---- CUSTOMER & SYSTEM SUMMARY ----
    cust_lines = [
        f"<b>{L['prepared_for']}:</b>",
        f"<b>{_esc(quotation.customer_name)}</b> ({_esc(quotation.get_customer_category_display())})",
    ]
    if quotation.phone:
        cust_lines.append(f"{L['phone']}: {_esc(quotation.phone)}")
    if quotation.email:
        cust_lines.append(f"{L['email']}: {_esc(quotation.email)}")
    addr = ", ".join(p for p in [quotation.address, quotation.city] if p)
    if addr:
        cust_lines.append(_esc(addr))

    sys_lines = [f"<b>{L['system_overview']}:</b>"]
    if quotation.system_capacity_kw:
        sys_lines.append(f"{L['capacity']}: <b>{quotation.system_capacity_kw} kW</b> ({_esc(quotation.get_system_type_display())})")
    else:
        sys_lines.append(f"{L['system_type']}: {_esc(quotation.get_system_type_display())}")
    if quotation.panel_wattage or quotation.number_of_panels:
        sys_lines.append(f"{L['panels']}: {quotation.number_of_panels or '-'} x {quotation.panel_wattage or '-'} W")
    if quotation.inverter_capacity:
        sys_lines.append(f"{L['inverter']}: {_esc(quotation.inverter_capacity)}")
    if quotation.estimated_monthly_generation:
        sys_lines.append(f"{L['est_gen']}: ~{quotation.estimated_monthly_generation} kWh/month*")
    sys_lines.append(f"{L['pricing_mode']}: {L['tax_inclusive'] if quotation.tax_mode == 'inclusive' else L['tax_exclusive']}")

    info_table = Table(
        [[Paragraph("<br/>".join(cust_lines), s_normal), Paragraph("<br/>".join(sys_lines), s_normal)]],
        colWidths=[page_w * 0.54, page_w * 0.46],
    )
    info_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), light_bg),
        ("BOX", (0, 0), (-1, -1), 0.5, border_col),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, border_col),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 5 * mm))

    # ---- ITEM TABLE (repeating headers across pages) ----
    col_widths = [
        page_w * 0.05,  # #
        page_w * 0.25,  # Item
        page_w * 0.20,  # Description
        page_w * 0.09,  # Qty
        page_w * 0.12,  # Unit Price
        page_w * 0.09,  # Disc
        page_w * 0.08,  # GST
        page_w * 0.12,  # Amount
    ]
    item_rows = [[
        Paragraph("#", s_th),
        Paragraph(L["th_item"], s_th),
        Paragraph(L["th_specs"], s_th),
        Paragraph(L["th_qty"], s_th_r),
        Paragraph(L["th_price"], s_th_r),
        Paragraph(L["th_disc"], s_th_r),
        Paragraph(L["th_gst"], s_th_r),
        Paragraph(L["th_amt"], s_th_r),
    ]]

    for idx, item in enumerate(quotation.items.all(), start=1):
        meta_parts = [p for p in [item.brand, item.model_number] if p]
        name_html = f"<b>{_esc(item.item_name)}</b>"
        if meta_parts:
            name_html += f"<br/><font size='6.8' color='#4B5563'>{_esc(' | '.join(meta_parts))}</font>"
        desc_html = _esc(item.description or item.category or "-")
        disc_txt = _safe_inr(item.discount_amount) if item.discount_amount else "-"
        gst_txt = f"{item.gst_rate:.1f}%<br/><font size='6.5' color='#4B5563'>{_safe_inr(item.gst_amount)}</font>" if item.gst_rate else "0%"

        item_rows.append([
            Paragraph(str(idx), s_td),
            Paragraph(name_html, s_td),
            Paragraph(desc_html, s_td),
            Paragraph(f"{item.quantity:g} {_esc(item.unit)}", s_td_r),
            Paragraph(_safe_inr(item.unit_price), s_td_r),
            Paragraph(disc_txt, s_td_r),
            Paragraph(gst_txt, s_td_r),
            Paragraph(f"<b>{_safe_inr(item.line_total)}</b>", s_td_r),
        ])

    if len(item_rows) == 1:
        item_rows.append([Paragraph("-", s_td), Paragraph(L["no_items"], s_td), "", "", "", "", "", ""])

    items_table = Table(item_rows, colWidths=col_widths, repeatRows=1)
    items_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), primary_hex),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F9FAFB")]),
        ("GRID", (0, 0), (-1, -1), 0.4, border_col),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(items_table)
    story.append(Spacer(1, 5 * mm))

    # ---- FINANCIAL SUMMARY & TAX BREAKDOWN ----
    tax_lines = [f"<b>{L['gst_summary']}</b>"]
    for tb in quotation.tax_breakdowns.all():
        tax_lines.append(f"{_esc(tb.tax_name)}: Taxable {_safe_inr(tb.taxable_amount)} | Tax {_safe_inr(tb.tax_amount)}")
    if quotation.tax_breakdowns.count() == 0:
        tax_lines.append(L["no_gst"])

    if quotation.customer_notes:
        tax_lines.append("")
        tax_lines.append(f"<b>{L['cust_notes']}:</b> {_esc(quotation.customer_notes)}")

    fin_rows = [
        [Paragraph(L["subtotal"], s_normal), Paragraph(_safe_inr(quotation.subtotal), s_td_r)],
    ]
    if quotation.item_discount_total > 0:
        fin_rows.append([Paragraph(L["item_disc"], s_normal), Paragraph(f"-{_safe_inr(quotation.item_discount_total)}", s_td_r)])
    if quotation.additional_discount > 0:
        fin_rows.append([Paragraph(L["add_disc"], s_normal), Paragraph(f"-{_safe_inr(quotation.additional_discount)}", s_td_r)])
    fin_rows.append([Paragraph(L["taxable"], s_normal), Paragraph(_safe_inr(quotation.taxable_amount), s_td_r)])
    fin_rows.append([Paragraph(L["total_gst"], s_normal), Paragraph(_safe_inr(quotation.gst_total), s_td_r)])
    if quotation.additional_charges > 0:
        fin_rows.append([Paragraph(L["add_charges"], s_normal), Paragraph(_safe_inr(quotation.additional_charges), s_td_r)])
    if quotation.transportation_charges > 0:
        fin_rows.append([Paragraph(L["transport"], s_normal), Paragraph(_safe_inr(quotation.transportation_charges), s_td_r)])
    fin_rows.append([
        Paragraph(f"<b>{L['grand_total']}</b>", ParagraphStyle("GT", parent=s_bold, fontSize=9.5, textColor=primary_hex)),
        Paragraph(f"<b>{_safe_inr(quotation.grand_total)}</b>", ParagraphStyle("GTR", parent=s_bold, fontSize=9.5, alignment=2, textColor=primary_hex)),
    ])
    if quotation.advance_payment > 0:
        fin_rows.append([Paragraph(L["advance"], s_normal), Paragraph(_safe_inr(quotation.advance_payment), s_td_r)])
        fin_rows.append([Paragraph(f"<b>{L['balance']}</b>", s_bold), Paragraph(f"<b>{_safe_inr(quotation.remaining_balance)}</b>", ParagraphStyle("RBR", parent=s_bold, alignment=2))])

    fin_table = Table(fin_rows, colWidths=[page_w * 0.25, page_w * 0.19])
    fin_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, border_col),
        ("BACKGROUND", (0, -1 if quotation.advance_payment == 0 else -3), (-1, -1 if quotation.advance_payment == 0 else -3), light_bg),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))

    summary_wrap = Table(
        [[Paragraph("<br/>".join(tax_lines), s_normal), fin_table]],
        colWidths=[page_w * 0.56, page_w * 0.44],
    )
    summary_wrap.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (0, 0), 10),
    ]))
    story.append(KeepTogether([summary_wrap]))
    story.append(Spacer(1, 5 * mm))

    # ---- SEPARATE PM SURYA GHAR SUBSIDY INFORMATION SECTION (NEVER DEDUCTED FROM PAYABLE) ----
    if quotation.include_pm_surya_ghar or quotation.subsidy_estimate_amount:
        scheme_name = quotation.snapshot_subsidy_scheme_name or "PM Surya Ghar: Muft Bijli Yojana"
        sub_lines = [
            f"<font size='9.2' color='#0B3D5E'><b>{_esc(scheme_name)} — {L['sub_heading']}</b></font>",
        ]
        if quotation.snapshot_subsidy_scheme_status:
            ver_txt = (
                f"Verified on {quotation.snapshot_subsidy_verified_date.strftime('%d-%b-%Y')}"
                if quotation.snapshot_subsidy_verified and quotation.snapshot_subsidy_verified_date
                else ("Admin Verified" if quotation.snapshot_subsidy_verified else "Pending Admin Verification")
            )
            sub_lines.append(f"<b>{L['sub_status']}:</b> {_esc(quotation.snapshot_subsidy_scheme_status)} ({_esc(ver_txt)})")
        if quotation.snapshot_subsidy_rate_summary:
            sub_lines.append(f"<b>{L['sub_rates']}:</b> {_esc(quotation.snapshot_subsidy_rate_summary)}")
        if quotation.include_pm_surya_ghar and not quotation.snapshot_subsidy_eligible:
            sub_lines.append(f"<b>{L['sub_not_elig']} ({_safe_inr(0)})</b>")
        elif quotation.subsidy_estimate_amount is not None:
            sub_lines.append(f"<b>{L['sub_est']}:</b> <b>{_safe_inr(quotation.subsidy_estimate_amount)}</b>")
        if quotation.snapshot_subsidy_eligibility_note:
            sub_lines.append(f"<b>{L['sub_elig_note']}:</b> {_esc(quotation.snapshot_subsidy_eligibility_note)}")
        if quotation.snapshot_vendor_registered_verified and quotation.snapshot_vendor_registration_number:
            sub_lines.append(f"<b>{L['sub_vendor']}:</b> {_esc(quotation.snapshot_vendor_registration_number)}")
        portal_url = quotation.snapshot_subsidy_source_url or "https://pmsuryaghar.gov.in"
        sub_lines.append(f"<b>{L['sub_portal']}:</b> {_esc(portal_url)}")
        sub_lines.append(f"<b>{L['sub_important']}</b>")
        disc_note = quotation.subsidy_estimate_note or (
            "Actual subsidy depends strictly on customer eligibility, current scheme rules, official vendor "
            "requirements, DISCOM approvals, and government approval/disbursement. This is an estimate only, not a guarantee."
        )
        sub_lines.append(f"<font size='7' color='#4B5563'>{_esc(disc_note)}</font>")

        sub_table = Table([[Paragraph("<br/>".join(sub_lines), s_normal)]], colWidths=[page_w])
        sub_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EFF6FF")),
            ("BOX", (0, 0), (-1, -1), 0.9, colors.HexColor("#1D4ED8")),
            ("LINEBEFORE", (0, 0), (0, -1), 3.5, colors.HexColor("#1D4ED8")),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("LEFTPADDING", (0, 0), (-1, -1), 9),
            ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ]))
        story.append(KeepTogether([sub_table]))
        story.append(Spacer(1, 5 * mm))

    # ---- SCOPE / PAYMENT / TIMELINE / WARRANTY / TERMS ----
    term_blocks = []
    if quotation.installation_scope:
        term_blocks.append((L["scope"], quotation.installation_scope))
    if quotation.snapshot_payment_terms:
        term_blocks.append((L["payment_terms"], quotation.snapshot_payment_terms))
    if quotation.snapshot_installation_timeline:
        term_blocks.append((L["timeline"], quotation.snapshot_installation_timeline))
    if quotation.warranty_details or quotation.snapshot_warranty_terms:
        term_blocks.append((L["warranty"], quotation.warranty_details or quotation.snapshot_warranty_terms))
    if quotation.technical_notes:
        term_blocks.append((L["tech_notes"], quotation.technical_notes))
    if quotation.snapshot_terms_and_conditions:
        term_blocks.append((L["terms"], quotation.snapshot_terms_and_conditions))

    for heading, body in term_blocks:
        story.append(KeepTogether([
            Paragraph(heading, s_sec),
            Paragraph(_esc(body).replace("\n", "<br/>"), s_muted),
            Spacer(1, 2.5 * mm),
        ]))

    # ---- SIGNATURES ----
    story.append(Spacer(1, 6 * mm))
    sig_img = _load_storage_image(quotation.snapshot_signature_name, 34, 15)
    auth_parts = [f"<b>For {_esc(quotation.snapshot_business_name or '[BUSINESS NAME]')}</b>"]
    if sig_img:
        auth_cell = [Paragraph(auth_parts[0], s_normal), Spacer(1, 2 * mm), sig_img]
    else:
        auth_cell = [Paragraph(auth_parts[0], s_normal), Spacer(1, 14 * mm)]
    sig_label = quotation.snapshot_signatory_name or ""
    sig_title = quotation.snapshot_signatory_title or L["auth_sig"]
    auth_cell.append(Paragraph(f"{_esc(sig_label)}<br/><i>{_esc(sig_title)}</i>" if sig_label else f"<i>{_esc(sig_title)}</i>", s_muted))

    cust_sig = [
        Paragraph(f"<b>{L['cust_accept']}</b>", s_normal),
        Spacer(1, 14 * mm),
        Paragraph(L["sig_date"], s_muted),
    ]
    sig_table = Table([[cust_sig, auth_cell]], colWidths=[page_w * 0.5, page_w * 0.5])
    sig_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
        ("BOX", (0, 0), (-1, -1), 0.5, border_col),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, border_col),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(KeepTogether([sig_table]))

    footer_text = quotation.snapshot_footer_text or "Thank you for considering our solar energy solutions."

    def draw_footer(canvas, pdf_doc):
        canvas.saveState()
        canvas.setStrokeColor(border_col)
        canvas.setLineWidth(0.5)
        canvas.line(margin, 13 * mm, A4[0] - margin, 13 * mm)
        canvas.setFont(active_regular, 7)
        canvas.setFillColor(muted_hex)
        canvas.drawString(margin, 9 * mm, footer_text[:110])
        canvas.drawRightString(A4[0] - margin, 9 * mm, f"{quotation.quotation_number}  |  {L['page']} {pdf_doc.page}")
        canvas.restoreState()

    doc.build(story, onFirstPage=draw_footer, onLaterPages=draw_footer)
    return buffer.getvalue()
