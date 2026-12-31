import io
import os
from pathlib import Path
from django.core.files.storage import default_storage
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


_FONTS_REGISTERED = False
FONT_REGULAR = "Helvetica"
FONT_BOLD = "Helvetica-Bold"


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
    _register_unicode_fonts()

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
    s_normal = ParagraphStyle("SN", parent=styles["Normal"], fontName=FONT_REGULAR, fontSize=8.5, leading=11.5, textColor=colors.HexColor("#1F2937"))
    s_muted = ParagraphStyle("SM", parent=s_normal, fontSize=7.5, leading=10, textColor=muted_hex)
    s_bold = ParagraphStyle("SB", parent=s_normal, fontName=FONT_BOLD)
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
        "<font size='14' color='#0B3D5E'><b>QUOTATION</b></font>",
        f"<b>No:</b> {_esc(quotation.quotation_number)}",
        f"<b>Revision:</b> v{quotation.revision_number}",
        f"<b>Date:</b> {quotation.quotation_date.strftime('%d-%b-%Y')}",
        f"<b>Valid Until:</b> {quotation.validity_date.strftime('%d-%b-%Y')}",
        f"<b>Status:</b> {_esc(quotation.get_status_display())}",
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
        f"<b>Prepared For:</b>",
        f"<b>{_esc(quotation.customer_name)}</b> ({_esc(quotation.get_customer_category_display())})",
    ]
    if quotation.phone:
        cust_lines.append(f"Phone: {_esc(quotation.phone)}")
    if quotation.email:
        cust_lines.append(f"Email: {_esc(quotation.email)}")
    addr = ", ".join(p for p in [quotation.address, quotation.city] if p)
    if addr:
        cust_lines.append(_esc(addr))

    sys_lines = ["<b>Proposed System Overview:</b>"]
    if quotation.system_capacity_kw:
        sys_lines.append(f"Capacity: <b>{quotation.system_capacity_kw} kW</b> ({_esc(quotation.get_system_type_display())})")
    else:
        sys_lines.append(f"System Type: {_esc(quotation.get_system_type_display())}")
    if quotation.panel_wattage or quotation.number_of_panels:
        sys_lines.append(f"Panels: {quotation.number_of_panels or '-'} x {quotation.panel_wattage or '-'} W")
    if quotation.inverter_capacity:
        sys_lines.append(f"Inverter: {_esc(quotation.inverter_capacity)}")
    if quotation.estimated_monthly_generation:
        sys_lines.append(f"Est. Generation: ~{quotation.estimated_monthly_generation} kWh/month*")
    sys_lines.append(f"Pricing Mode: {'Tax Inclusive' if quotation.tax_mode == 'inclusive' else 'Tax Exclusive'}")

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
        Paragraph("Item / Service", s_th),
        Paragraph("Specs / Description", s_th),
        Paragraph("Qty", s_th_r),
        Paragraph("Unit Price", s_th_r),
        Paragraph("Disc.", s_th_r),
        Paragraph("GST", s_th_r),
        Paragraph("Amount", s_th_r),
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
        item_rows.append([Paragraph("-", s_td), Paragraph("No line items added.", s_td), "", "", "", "", "", ""])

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
    tax_lines = ["<b>GST Summary</b>"]
    for tb in quotation.tax_breakdowns.all():
        tax_lines.append(f"{_esc(tb.tax_name)}: Taxable {_safe_inr(tb.taxable_amount)} | Tax {_safe_inr(tb.tax_amount)}")
    if quotation.tax_breakdowns.count() == 0:
        tax_lines.append("No GST applied / 0%.")

    if quotation.customer_notes:
        tax_lines.append("")
        tax_lines.append(f"<b>Customer Notes:</b> {_esc(quotation.customer_notes)}")

    fin_rows = [
        [Paragraph("Subtotal (Gross)", s_normal), Paragraph(_safe_inr(quotation.subtotal), s_td_r)],
    ]
    if quotation.item_discount_total > 0:
        fin_rows.append([Paragraph("Item Discounts", s_normal), Paragraph(f"-{_safe_inr(quotation.item_discount_total)}", s_td_r)])
    if quotation.additional_discount > 0:
        fin_rows.append([Paragraph("Additional Discount", s_normal), Paragraph(f"-{_safe_inr(quotation.additional_discount)}", s_td_r)])
    fin_rows.append([Paragraph("Taxable Amount", s_normal), Paragraph(_safe_inr(quotation.taxable_amount), s_td_r)])
    fin_rows.append([Paragraph("Total GST", s_normal), Paragraph(_safe_inr(quotation.gst_total), s_td_r)])
    if quotation.additional_charges > 0:
        fin_rows.append([Paragraph("Additional Charges", s_normal), Paragraph(_safe_inr(quotation.additional_charges), s_td_r)])
    if quotation.transportation_charges > 0:
        fin_rows.append([Paragraph("Transportation Charges", s_normal), Paragraph(_safe_inr(quotation.transportation_charges), s_td_r)])
    fin_rows.append([
        Paragraph("<b>Grand Total</b>", ParagraphStyle("GT", parent=s_bold, fontSize=9.5, textColor=primary_hex)),
        Paragraph(f"<b>{_safe_inr(quotation.grand_total)}</b>", ParagraphStyle("GTR", parent=s_bold, fontSize=9.5, alignment=2, textColor=primary_hex)),
    ])
    if quotation.advance_payment > 0:
        fin_rows.append([Paragraph("Advance Payment", s_normal), Paragraph(_safe_inr(quotation.advance_payment), s_td_r)])
        fin_rows.append([Paragraph("<b>Remaining Balance</b>", s_bold), Paragraph(f"<b>{_safe_inr(quotation.remaining_balance)}</b>", ParagraphStyle("RBR", parent=s_bold, alignment=2))])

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
            f"<font size='9.2' color='#0B3D5E'><b>{_esc(scheme_name)} — Optional Subsidy Information (Separate Estimate)</b></font>",
        ]
        if quotation.snapshot_subsidy_scheme_status:
            ver_txt = (
                f"Verified on {quotation.snapshot_subsidy_verified_date.strftime('%d-%b-%Y')}"
                if quotation.snapshot_subsidy_verified and quotation.snapshot_subsidy_verified_date
                else ("Admin Verified" if quotation.snapshot_subsidy_verified else "Pending Admin Verification")
            )
            sub_lines.append(f"<b>Scheme Status (at quotation issue):</b> {_esc(quotation.snapshot_subsidy_scheme_status)} ({_esc(ver_txt)})")
        if quotation.snapshot_subsidy_rate_summary:
            sub_lines.append(f"<b>Configured Slab Rates:</b> {_esc(quotation.snapshot_subsidy_rate_summary)}")
        if quotation.include_pm_surya_ghar and not quotation.snapshot_subsidy_eligible:
            sub_lines.append(f"<b>Estimated PM Surya Ghar CFA:</b> Not Eligible ({_safe_inr(0)})")
        elif quotation.subsidy_estimate_amount is not None:
            sub_lines.append(f"<b>Estimated PM Surya Ghar CFA (Estimate Only):</b> <b>{_safe_inr(quotation.subsidy_estimate_amount)}</b>")
        if quotation.snapshot_subsidy_eligibility_note:
            sub_lines.append(f"<b>Eligibility Note:</b> {_esc(quotation.snapshot_subsidy_eligibility_note)}")
        if quotation.snapshot_vendor_registered_verified and quotation.snapshot_vendor_registration_number:
            sub_lines.append(f"<b>Verified Vendor Registration:</b> {_esc(quotation.snapshot_vendor_registration_number)}")
        portal_url = quotation.snapshot_subsidy_source_url or "https://pmsuryaghar.gov.in"
        sub_lines.append(f"<b>Official Portal:</b> {_esc(portal_url)}")
        sub_lines.append(
            "<b>Important:</b> Estimated subsidy is <b>NOT deducted</b> from the quotation total, advance, "
            "remaining balance, or customer payable amount. Payable amount remains independent of subsidy."
        )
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
        term_blocks.append((f"Scope of Work", quotation.installation_scope))
    if quotation.snapshot_payment_terms:
        term_blocks.append(("Payment Terms", quotation.snapshot_payment_terms))
    if quotation.snapshot_installation_timeline:
        term_blocks.append(("Installation Timeline", quotation.snapshot_installation_timeline))
    if quotation.warranty_details or quotation.snapshot_warranty_terms:
        term_blocks.append(("Warranty Terms", quotation.warranty_details or quotation.snapshot_warranty_terms))
    if quotation.technical_notes:
        term_blocks.append(("Technical Notes", quotation.technical_notes))
    if quotation.snapshot_terms_and_conditions:
        term_blocks.append(("Terms & Conditions", quotation.snapshot_terms_and_conditions))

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
    sig_title = quotation.snapshot_signatory_title or "Authorized Signatory"
    auth_cell.append(Paragraph(f"{_esc(sig_label)}<br/><i>{_esc(sig_title)}</i>" if sig_label else f"<i>{_esc(sig_title)}</i>", s_muted))

    cust_sig = [
        Paragraph("<b>Customer Acceptance</b>", s_normal),
        Spacer(1, 14 * mm),
        Paragraph("Signature & Date", s_muted),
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
        canvas.setFont(FONT_REGULAR, 7)
        canvas.setFillColor(muted_hex)
        canvas.drawString(margin, 9 * mm, footer_text[:110])
        canvas.drawRightString(A4[0] - margin, 9 * mm, f"{quotation.quotation_number}  |  Page {pdf_doc.page}")
        canvas.restoreState()

    doc.build(story, onFirstPage=draw_footer, onLaterPages=draw_footer)
    return buffer.getvalue()
