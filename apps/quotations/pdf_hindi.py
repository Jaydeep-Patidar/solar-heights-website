"""
Cross-platform Hindi (Devanagari) Quotation PDF renderer using fpdf2 + uharfbuzz
and bundled NotoSansDevanagari / NotoSans TTF fonts in static/fonts/.

Works identically on Windows local dev AND Render Free Linux with ZERO system
binaries, ZERO apt-get packages, ZERO Chrome, and ZERO missing glyph boxes (□□□).
"""
import io
import tempfile
from pathlib import Path

from django.conf import settings
from django.core.files.storage import default_storage
from fpdf import FPDF
from PIL import Image as PILImage

from apps.core.utils import format_inr

FONTS_DIR = Path(settings.BASE_DIR) / "static" / "fonts"


def _load_storage_bytes_to_temp(storage_name: str, tmpdir: Path, max_w_mm: float, max_h_mm: float):
    """Safely fetch image from local or Cloudinary storage and return (path, w_mm, h_mm)."""
    if not storage_name:
        return None
    try:
        if not default_storage.exists(storage_name):
            return None
        with default_storage.open(storage_name, "rb") as f:
            raw = f.read()
        with PILImage.open(io.BytesIO(raw)) as im:
            im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
            w, h = im.size
            if w <= 0 or h <= 0:
                return None
            out_path = tmpdir / (Path(storage_name).stem + ".png")
            im.save(out_path, format="PNG")
        aspect = w / float(h)
        tw = max_w_mm
        th = tw / aspect
        if th > max_h_mm:
            th = max_h_mm
            tw = th * aspect
        return str(out_path), tw, th
    except Exception:
        return None


def _draw_row_cells(pdf: FPDF, cells: list[tuple[float, str, str, bool]], line_h: float = 4.6, pad_x: float = 1.8, pad_y: float = 1.8, fill_rgb=None, text_rgb=(31, 41, 55), border_rgb=(209, 213, 219), bold_col: bool = False):
    """Render a multi-column wrapped table row with consistent height and borders."""
    x0 = pdf.get_x()
    y0 = pdf.get_y()
    max_h = line_h + 2 * pad_y

    # Measure required height across all columns
    wrapped_heights = []
    for width, text, align, is_bold in cells:
        pdf.set_font("NotoDeva", "B" if (is_bold or bold_col) else "", pdf.font_size_pt)
        inner_w = max(4.0, width - 2 * pad_x)
        lines = pdf.multi_cell(inner_w, line_h, text, dry_run=True, output="LINES")
        wrapped_heights.append(max(1, len(lines)) * line_h + 2 * pad_y)
    row_h = max(max_h, max(wrapped_heights, default=max_h))

    # Page break check
    if y0 + row_h > pdf.h - pdf.b_margin:
        pdf.add_page()
        y0 = pdf.get_y()

    cx = x0
    pdf.set_draw_color(*border_rgb)
    pdf.set_line_width(0.2)
    for width, text, align, is_bold in cells:
        if fill_rgb is not None:
            pdf.set_fill_color(*fill_rgb)
            pdf.rect(cx, y0, width, row_h, style="DF")
        else:
            pdf.rect(cx, y0, width, row_h, style="D")
        pdf.set_xy(cx + pad_x, y0 + pad_y)
        pdf.set_text_color(*text_rgb)
        pdf.set_font("NotoDeva", "B" if (is_bold or bold_col) else "", pdf.font_size_pt)
        pdf.multi_cell(max(4.0, width - 2 * pad_x), line_h, text, align=align)
        cx += width

    pdf.set_xy(x0, y0 + row_h)
    return row_h


def render_hindi_quotation_pdf_fpdf(quotation, labels: dict, hi_status: dict, hi_category: dict, hi_system_type: dict, hi_scheme_status: dict) -> bytes:
    """Render a HarfBuzz-shaped A4 Hindi quotation PDF using bundled static Noto fonts."""
    deva_reg = FONTS_DIR / "NotoSansDevanagari-Regular.ttf"
    deva_bold = FONTS_DIR / "NotoSansDevanagari-Bold.ttf"
    latin_reg = FONTS_DIR / "NotoSans-Regular.ttf"
    latin_bold = FONTS_DIR / "NotoSans-Bold.ttf"
    if not (deva_reg.exists() and deva_bold.exists() and latin_reg.exists() and latin_bold.exists()):
        raise FileNotFoundError("Bundled Noto Sans Devanagari / Noto Sans fonts missing in static/fonts/.")

    L = labels
    footer_text = (quotation.snapshot_footer_text or "हमारे सोलर ऊर्जा समाधान पर विचार करने के लिए धन्यवाद।").strip()
    q_num = quotation.quotation_number
    page_label = L["page"]

    class _HindiPDF(FPDF):
        def footer(self):
            self.set_y(-13)
            self.set_draw_color(209, 213, 219)
            self.set_line_width(0.25)
            self.line(12, self.get_y(), self.w - 12, self.get_y())
            self.set_y(-11)
            self.set_font("NotoDeva", "", 7)
            self.set_text_color(107, 114, 128)
            self.cell(self.w - 60, 5, footer_text[:95], align="L")
            self.cell(36, 5, f"{q_num} | {page_label} {self.page_no()}/{{nb}}", align="R")

    pdf = _HindiPDF(orientation="P", unit="mm", format="A4")
    pdf.set_margins(12, 12, 12)
    pdf.set_auto_page_break(auto=True, margin=17)
    pdf.alias_nb_pages()

    pdf.add_font("NotoDeva", "", str(deva_reg))
    pdf.add_font("NotoDeva", "B", str(deva_bold))
    pdf.add_font("NotoLatin", "", str(latin_reg))
    pdf.add_font("NotoLatin", "B", str(latin_bold))
    # Fallback font handles English, digits, punctuation, and ₹ seamlessly
    pdf.set_fallback_fonts(["NotoLatin"], exact_match=False)
    pdf.set_text_shaping(use_shaping_engine=True)

    pdf.add_page()
    page_w = pdf.w - 24  # 186 mm printable width

    PRIMARY = (11, 61, 94)     # #0B3D5E
    ACCENT = (244, 180, 0)     # #F4B400
    LIGHT_BG = (243, 246, 249) # #F3F6F9
    ZEBRA_BG = (249, 250, 251) # #F9FAFB
    TEXT = (31, 41, 55)        # #1F2937
    MUTED = (75, 85, 99)       # #4B5563
    BLUE_BG = (239, 246, 255)  # #EFF6FF
    BLUE_BD = (29, 78, 216)    # #1D4ED8

    with tempfile.TemporaryDirectory() as tmpdir_s:
        tmpdir = Path(tmpdir_s)

        # ---- HEADER ----
        y_hdr_start = pdf.get_y()
        logo_info = _load_storage_bytes_to_temp(quotation.snapshot_logo_name, tmpdir, 36, 17)
        if logo_info:
            lp, lw, lh = logo_info
            pdf.image(lp, x=12, y=y_hdr_start, w=lw, h=lh)
            left_y = y_hdr_start + lh + 2
        else:
            left_y = y_hdr_start

        left_w = page_w * 0.58
        right_w = page_w * 0.42

        pdf.set_xy(12, left_y)
        pdf.set_font("NotoDeva", "B", 13)
        pdf.set_text_color(*PRIMARY)
        pdf.multi_cell(left_w, 6, quotation.snapshot_business_name or "SOLAR HEIGHTS", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("NotoDeva", "", 8)
        pdf.set_text_color(*MUTED)
        if quotation.snapshot_address:
            pdf.set_x(12)
            pdf.multi_cell(left_w, 4.4, quotation.snapshot_address.replace("\r\n", "\n"), new_x="LMARGIN", new_y="NEXT")
        contact_parts = []
        if quotation.snapshot_phone:
            contact_parts.append(f"{L['phone']}: {quotation.snapshot_phone}")
        if quotation.snapshot_email:
            contact_parts.append(f"{L['email']}: {quotation.snapshot_email}")
        if contact_parts:
            pdf.set_x(12)
            pdf.multi_cell(left_w, 4.4, " | ".join(contact_parts), new_x="LMARGIN", new_y="NEXT")
        if quotation.snapshot_website:
            pdf.set_x(12)
            pdf.multi_cell(left_w, 4.4, f"{L['web']}: {quotation.snapshot_website}", new_x="LMARGIN", new_y="NEXT")
        if quotation.snapshot_gstin:
            pdf.set_font("NotoDeva", "B", 8)
            pdf.set_text_color(*TEXT)
            pdf.set_x(12)
            pdf.multi_cell(left_w, 4.4, f"GSTIN: {quotation.snapshot_gstin}", new_x="LMARGIN", new_y="NEXT")
        left_end_y = pdf.get_y()

        # Right column: Quotation metadata
        rx = 12 + left_w
        pdf.set_xy(rx, y_hdr_start)
        pdf.set_font("NotoDeva", "B", 13.5)
        pdf.set_text_color(*PRIMARY)
        pdf.multi_cell(right_w, 6.2, L["doc_title"], align="R", new_x="LMARGIN", new_y="NEXT")
        status_label = hi_status.get(quotation.status, quotation.get_status_display())
        meta_lines = [
            f"{L['no']}: {quotation.quotation_number}",
            f"{L['revision']}: v{quotation.revision_number}",
            f"{L['date']}: {quotation.quotation_date.strftime('%d-%b-%Y')}",
            f"{L['valid_until']}: {quotation.validity_date.strftime('%d-%b-%Y')}",
            f"{L['status']}: {status_label}",
        ]
        pdf.set_font("NotoDeva", "", 8.2)
        pdf.set_text_color(*TEXT)
        for ml in meta_lines:
            pdf.set_x(rx)
            pdf.multi_cell(right_w, 4.6, ml, align="R", new_x="LMARGIN", new_y="NEXT")
        right_end_y = pdf.get_y()

        hdr_bottom = max(left_end_y, right_end_y) + 2.5
        pdf.set_draw_color(*ACCENT)
        pdf.set_line_width(0.8)
        pdf.line(12, hdr_bottom, pdf.w - 12, hdr_bottom)
        pdf.set_y(hdr_bottom + 4.5)

        # ---- CUSTOMER & SYSTEM INFO BOX ----
        cat_label = hi_category.get(quotation.customer_category, quotation.get_customer_category_display())
        sys_label = hi_system_type.get(quotation.system_type, quotation.get_system_type_display())
        cust_lines = [f"{L['prepared_for']}:", f"{quotation.customer_name} ({cat_label})"]
        if quotation.phone:
            cust_lines.append(f"{L['phone']}: {quotation.phone}")
        if quotation.email:
            cust_lines.append(f"{L['email']}: {quotation.email}")
        addr = ", ".join(p for p in [quotation.address, quotation.city] if p)
        if addr:
            cust_lines.append(addr)

        sys_lines = [f"{L['system_overview']}:"]
        if quotation.system_capacity_kw:
            sys_lines.append(f"{L['capacity']}: {quotation.system_capacity_kw} kW ({sys_label})")
        else:
            sys_lines.append(f"{L['system_type']}: {sys_label}")
        if quotation.panel_wattage or quotation.number_of_panels:
            sys_lines.append(f"{L['panels']}: {quotation.number_of_panels or '-'} × {quotation.panel_wattage or '-'} W")
        if quotation.inverter_capacity:
            sys_lines.append(f"{L['inverter']}: {quotation.inverter_capacity}")
        if quotation.estimated_monthly_generation:
            sys_lines.append(f"{L['est_gen']}: ~{quotation.estimated_monthly_generation} kWh/{L['per_month']}*")
        pm = L["tax_inclusive"] if quotation.tax_mode == "inclusive" else L["tax_exclusive"]
        sys_lines.append(f"{L['pricing_mode']}: {pm}")

        pdf.set_font("NotoDeva", "", 8.2)
        _draw_row_cells(
            pdf,
            [
                (page_w * 0.54, "\n".join(cust_lines), "L", False),
                (page_w * 0.46, "\n".join(sys_lines), "L", False),
            ],
            line_h=4.6,
            pad_x=3.0,
            pad_y=2.6,
            fill_rgb=LIGHT_BG,
            text_rgb=TEXT,
        )
        pdf.ln(4.5)

        # ---- ITEM TABLE ----
        col_w = [
            page_w * 0.045, # #
            page_w * 0.255, # item
            page_w * 0.195, # desc
            page_w * 0.095, # qty
            page_w * 0.115, # price
            page_w * 0.085, # disc
            page_w * 0.090, # gst
            page_w * 0.120, # amt
        ]

        def _render_items_header():
            pdf.set_font("NotoDeva", "B", 7.6)
            _draw_row_cells(
                pdf,
                [
                    (col_w[0], "#", "L", True),
                    (col_w[1], L["th_item"], "L", True),
                    (col_w[2], L["th_specs"], "L", True),
                    (col_w[3], L["th_qty"], "R", True),
                    (col_w[4], L["th_price"], "R", True),
                    (col_w[5], L["th_disc"], "R", True),
                    (col_w[6], L["th_gst"], "R", True),
                    (col_w[7], L["th_amt"], "R", True),
                ],
                line_h=4.4,
                pad_x=1.5,
                pad_y=2.0,
                fill_rgb=PRIMARY,
                text_rgb=(255, 255, 255),
                border_rgb=PRIMARY,
                bold_col=True,
            )

        _render_items_header()
        items = list(quotation.items.all())
        pdf.set_font("NotoDeva", "", 7.5)
        if not items:
            _draw_row_cells(
                pdf,
                [(page_w, L["no_items"], "C", False)],
                line_h=4.8,
                pad_x=2.0,
                pad_y=2.4,
                text_rgb=MUTED,
            )
        else:
            for idx, item in enumerate(items, start=1):
                meta = " | ".join(p for p in [item.brand, item.model_number] if p)
                name_txt = f"{item.item_name}\n{meta}" if meta else item.item_name
                desc_txt = item.description or item.category or "-"
                disc_txt = format_inr(item.discount_amount) if item.discount_amount else "-"
                gst_txt = f"{item.gst_rate:.1f}%\n{format_inr(item.gst_amount)}" if item.gst_rate else "0%"
                bg = ZEBRA_BG if idx % 2 == 0 else (255, 255, 255)
                pdf.set_font("NotoDeva", "", 7.4)
                prev_page = pdf.page_no()
                _draw_row_cells(
                    pdf,
                    [
                        (col_w[0], str(idx), "L", False),
                        (col_w[1], name_txt, "L", False),
                        (col_w[2], desc_txt, "L", False),
                        (col_w[3], f"{item.quantity:g} {item.unit}", "R", False),
                        (col_w[4], format_inr(item.unit_price), "R", False),
                        (col_w[5], disc_txt, "R", False),
                        (col_w[6], gst_txt, "R", False),
                        (col_w[7], format_inr(item.line_total), "R", True),
                    ],
                    line_h=4.2,
                    pad_x=1.4,
                    pad_y=1.9,
                    fill_rgb=bg,
                    text_rgb=TEXT,
                )
                if pdf.page_no() > prev_page:
                    # Item moved cleanly to new page; keep normal flow
                    pass

        pdf.ln(4.5)

        # ---- TAX BREAKDOWN + FINANCIAL SUMMARY ----
        y_sum_start = pdf.get_y()
        tax_lines = [L["gst_summary"]]
        tbs = list(quotation.tax_breakdowns.all())
        if tbs:
            for tb in tbs:
                tax_lines.append(f"{tb.tax_name}: {L['taxable']} {format_inr(tb.taxable_amount)} | {L['tax']} {format_inr(tb.tax_amount)}")
        else:
            tax_lines.append(L["no_gst"])
        if quotation.customer_notes:
            tax_lines.append("")
            tax_lines.append(f"{L['cust_notes']}: {quotation.customer_notes}")

        fin_rows = [(L["subtotal"], format_inr(quotation.subtotal), False, False)]
        if quotation.item_discount_total > 0:
            fin_rows.append((L["item_disc"], f"-{format_inr(quotation.item_discount_total)}", False, False))
        if quotation.additional_discount > 0:
            fin_rows.append((L["add_disc"], f"-{format_inr(quotation.additional_discount)}", False, False))
        fin_rows.append((L["taxable"], format_inr(quotation.taxable_amount), False, False))
        fin_rows.append((L["total_gst"], format_inr(quotation.gst_total), False, False))
        if quotation.additional_charges > 0:
            fin_rows.append((L["add_charges"], format_inr(quotation.additional_charges), False, False))
        if quotation.transportation_charges > 0:
            fin_rows.append((L["transport"], format_inr(quotation.transportation_charges), False, False))
        fin_rows.append((L["grand_total"], format_inr(quotation.grand_total), True, True))
        if quotation.advance_payment > 0:
            fin_rows.append((L["advance"], format_inr(quotation.advance_payment), False, False))
            fin_rows.append((L["balance"], format_inr(quotation.remaining_balance), True, False))

        est_fin_h = len(fin_rows) * 6.5 + 4
        if y_sum_start + est_fin_h > pdf.h - pdf.b_margin:
            pdf.add_page()
            y_sum_start = pdf.get_y()

        left_sum_w = page_w * 0.54
        right_sum_w = page_w * 0.46

        pdf.set_xy(12, y_sum_start)
        pdf.set_font("NotoDeva", "B", 8.4)
        pdf.set_text_color(*TEXT)
        pdf.multi_cell(left_sum_w - 4, 4.6, tax_lines[0], new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("NotoDeva", "", 7.8)
        pdf.set_text_color(*MUTED)
        for tl in tax_lines[1:]:
            pdf.set_x(12)
            pdf.multi_cell(left_sum_w - 4, 4.4, tl, new_x="LMARGIN", new_y="NEXT")
        y_left_end = pdf.get_y()

        fin_x = 12 + left_sum_w
        pdf.set_xy(fin_x, y_sum_start)
        for lbl, val, is_bold, is_grand in fin_rows:
            pdf.set_x(fin_x)
            pdf.set_font("NotoDeva", "B" if is_bold else "", 9.2 if is_grand else 8.0)
            _draw_row_cells(
                pdf,
                [
                    (right_sum_w * 0.58, lbl, "L", is_bold),
                    (right_sum_w * 0.42, val, "R", is_bold),
                ],
                line_h=4.6 if is_grand else 4.2,
                pad_x=2.2,
                pad_y=1.6,
                fill_rgb=LIGHT_BG if is_grand else (255, 255, 255),
                text_rgb=PRIMARY if is_grand else TEXT,
            )
        pdf.set_y(max(y_left_end, pdf.get_y()) + 4.5)

        # ---- SEPARATE PM SURYA GHAR SUBSIDY BOX ----
        if quotation.include_pm_surya_ghar or quotation.subsidy_estimate_amount:
            ver_txt = (
                f"{quotation.snapshot_subsidy_verified_date.strftime('%d-%b-%Y')} को सत्यापित"
                if quotation.snapshot_subsidy_verified and quotation.snapshot_subsidy_verified_date
                else ("एडमिन द्वारा सत्यापित" if quotation.snapshot_subsidy_verified else "एडमिन सत्यापन लंबित")
            )
            raw_st = quotation.snapshot_subsidy_scheme_status or ""
            st_hi = hi_scheme_status.get(raw_st, raw_st)
            scheme_name = quotation.snapshot_subsidy_scheme_name or "पीएम सूर्य घर: मुफ्त बिजली योजना"
            sub_lines = [f"{scheme_name} — {L['sub_heading']}"]
            if st_hi:
                sub_lines.append(f"{L['sub_status']}: {st_hi} ({ver_txt})")
            if quotation.snapshot_subsidy_rate_summary:
                sub_lines.append(f"{L['sub_rates']}: {quotation.snapshot_subsidy_rate_summary}")
            if quotation.include_pm_surya_ghar and not quotation.snapshot_subsidy_eligible:
                sub_lines.append(f"{L['sub_not_elig']} ({format_inr(0)})")
            elif quotation.subsidy_estimate_amount is not None:
                sub_lines.append(f"{L['sub_est']}: {format_inr(quotation.subsidy_estimate_amount)}")
            if quotation.snapshot_subsidy_eligibility_note:
                sub_lines.append(f"{L['sub_elig_note']}: {quotation.snapshot_subsidy_eligibility_note}")
            if quotation.snapshot_vendor_registered_verified and quotation.snapshot_vendor_registration_number:
                sub_lines.append(f"{L['sub_vendor']}: {quotation.snapshot_vendor_registration_number}")
            portal_url = quotation.snapshot_subsidy_source_url or "https://pmsuryaghar.gov.in"
            sub_lines.append(f"{L['sub_portal']}: {portal_url}")
            sub_lines.append(L["sub_important"])
            disc_note = quotation.subsidy_estimate_note or (
                "वास्तविक सब्सिडी ग्राहक की पात्रता, वर्तमान योजना नियमों, आधिकारिक वेंडर आवश्यकताओं, "
                "DISCOM स्वीकृति और सरकारी अनुमोदन पर निर्भर करती है। यह केवल अनुमान है, गारंटी नहीं।"
            )
            sub_lines.append(disc_note)

            pdf.set_font("NotoDeva", "", 7.8)
            inner_w = page_w - 6
            total_sub_lines = sum(
                max(1, len(pdf.multi_cell(inner_w, 4.3, ln, dry_run=True, output="LINES")))
                for ln in sub_lines
            )
            box_h = total_sub_lines * 4.3 + 6.0
            if pdf.get_y() + box_h > pdf.h - pdf.b_margin:
                pdf.add_page()
            by = pdf.get_y()
            pdf.set_fill_color(*BLUE_BG)
            pdf.set_draw_color(*BLUE_BD)
            pdf.set_line_width(0.3)
            pdf.rect(12, by, page_w, box_h, style="DF")
            pdf.set_fill_color(*BLUE_BD)
            pdf.rect(12, by, 1.5, box_h, style="F")

            pdf.set_xy(15.5, by + 2.8)
            for idx, ln in enumerate(sub_lines):
                pdf.set_x(15.5)
                if idx == 0:
                    pdf.set_font("NotoDeva", "B", 8.8)
                    pdf.set_text_color(*PRIMARY)
                elif ln == L["sub_important"]:
                    pdf.set_font("NotoDeva", "B", 7.6)
                    pdf.set_text_color(*TEXT)
                elif idx == len(sub_lines) - 1:
                    pdf.set_font("NotoDeva", "", 7.2)
                    pdf.set_text_color(*MUTED)
                else:
                    pdf.set_font("NotoDeva", "", 7.7)
                    pdf.set_text_color(*TEXT)
                pdf.multi_cell(inner_w, 4.3, ln, new_x="LMARGIN", new_y="NEXT")
            pdf.set_y(by + box_h + 4.5)

        # ---- TERMS & CONDITIONS ----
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

        for heading, body in term_blocks:
            pdf.set_font("NotoDeva", "", 7.6)
            est_h = 5.5 + len(pdf.multi_cell(page_w, 4.1, body, dry_run=True, output="LINES")) * 4.1 + 3
            if pdf.get_y() + est_h > pdf.h - pdf.b_margin:
                pdf.add_page()
            pdf.set_x(12)
            pdf.set_font("NotoDeva", "B", 8.8)
            pdf.set_text_color(*PRIMARY)
            pdf.multi_cell(page_w, 4.8, heading, new_x="LMARGIN", new_y="NEXT")
            pdf.set_x(12)
            pdf.set_font("NotoDeva", "", 7.6)
            pdf.set_text_color(*MUTED)
            pdf.multi_cell(page_w, 4.1, body, new_x="LMARGIN", new_y="NEXT")
            pdf.ln(2.2)

        # ---- SIGNATURES ----
        sig_box_h = 31
        if pdf.get_y() + sig_box_h + 4 > pdf.h - pdf.b_margin:
            pdf.add_page()
        sy = pdf.get_y() + 2
        half_w = page_w / 2.0
        pdf.set_draw_color(209, 213, 219)
        pdf.set_line_width(0.25)
        pdf.rect(12, sy, half_w, sig_box_h, style="D")
        pdf.rect(12 + half_w, sy, half_w, sig_box_h, style="D")

        # Customer acceptance
        pdf.set_xy(15, sy + 3)
        pdf.set_font("NotoDeva", "B", 8.4)
        pdf.set_text_color(*TEXT)
        pdf.cell(half_w - 6, 4.8, L["cust_accept"])
        pdf.set_xy(15, sy + sig_box_h - 7.5)
        pdf.set_font("NotoDeva", "", 7.5)
        pdf.set_text_color(*MUTED)
        pdf.cell(half_w - 6, 4.5, L["sig_date"])

        # Business signatory
        pdf.set_xy(15 + half_w, sy + 3)
        pdf.set_font("NotoDeva", "B", 8.4)
        pdf.set_text_color(*TEXT)
        pdf.cell(half_w - 6, 4.8, f"{L['for_biz']} {quotation.snapshot_business_name or 'SOLAR HEIGHTS'}")
        sig_info = _load_storage_bytes_to_temp(quotation.snapshot_signature_name, tmpdir, 30, 10)
        if sig_info:
            sp, sw, sh = sig_info
            pdf.image(sp, x=15 + half_w, y=sy + 8.5, w=sw, h=sh)
        raw_sig_title = (quotation.snapshot_signatory_title or "").strip()
        sig_title = L["auth_sig"] if (not raw_sig_title or raw_sig_title == "Authorized Signatory") else raw_sig_title
        sig_label_y = sy + sig_box_h - (10.5 if quotation.snapshot_signatory_name else 7.0)
        pdf.set_xy(15 + half_w, sig_label_y)
        pdf.set_font("NotoDeva", "", 7.4)
        pdf.set_text_color(*MUTED)
        if quotation.snapshot_signatory_name:
            pdf.multi_cell(half_w - 6, 3.8, f"{quotation.snapshot_signatory_name}\n{sig_title}", new_x="LMARGIN", new_y="NEXT")
        else:
            pdf.cell(half_w - 6, 4.5, sig_title)

    out = pdf.output()
    return bytes(out)
