import re
from django.utils.html import escape
from django.utils.safestring import mark_safe
from django.utils.text import slugify


def _substitute_business_placeholders(text: str, business=None) -> str:
    """Replace common English & Hindi legal placeholders dynamically from BusinessSettings."""
    if not text or not business:
        return text or ""
    biz_name = business.business_name or ""
    email = business.email or ""
    phone = business.phone_number or ""
    address = business.address or ""
    website = business.website_url or ""
    replacements = {
        # English placeholders
        "[Your Business Name]": biz_name,
        "[BUSINESS NAME]": biz_name,
        "[Your Business Email]": email,
        "[Your Business Phone Number]": phone,
        "[Your Business Address]": address,
        "[Your Website URL]": website,
        # Hindi placeholders (with & without nukta variants)
        "[आपका बिज़नेस नाम]": biz_name,
        "[आपका बिजनेस नाम]": biz_name,
        "[व्यवसाय का नाम]": biz_name,
        "[आपका बिज़नेस ईमेल]": email,
        "[आपका बिजनेस ईमेल]": email,
        "[आपका ईमेल]": email,
        "[आपका बिज़नेस फ़ोन नंबर]": phone,
        "[आपका बिजनेस फोन नंबर]": phone,
        "[आपका बिज़नेस फोन नंबर]": phone,
        "[आपका फ़ोन नंबर]": phone,
        "[आपका फोन नंबर]": phone,
        "[आपका बिज़नेस पता]": address,
        "[आपका बिजनेस पता]": address,
        "[आपका पता]": address,
        "[आपकी वेबसाइट का URL]": website,
        "[आपकी वेबसाइट का यूआरएल]": website,
        "[वेबसाइट का URL]": website,
    }
    out = text
    for placeholder, val in replacements.items():
        if val and placeholder in out:
            out = out.replace(placeholder, val)
    return out


def _format_inline(raw_text: str) -> str:
    """Safely escape HTML, then apply limited bold/italic/link/email/phone formatting."""
    text = escape(raw_text)

    # Protect explicit safe markdown links [label](https://...)
    link_tokens = []

    def _stash_link(match):
        label = match.group(1)
        url = match.group(2)
        if url.startswith(("https://", "http://", "mailto:", "tel:")):
            token = f"__LEGAL_LINK_{len(link_tokens)}__"
            attrs = ' target="_blank" rel="noopener noreferrer"' if url.startswith(("http://", "https://")) else ""
            link_tokens.append(f'<a href="{url}"{attrs}>{label}</a>')
            return token
        return match.group(0)

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _stash_link, text)

    # Bold & subtle italic
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)

    # Restore links
    for idx, html in enumerate(link_tokens):
        text = text.replace(f"__LEGAL_LINK_{idx}__", html)

    return text


def parse_legal_markdown(raw_content: str, page_title: str = "", business=None) -> dict:
    """
    Parse simple legal Markdown (#, ##, ###, **bold**, - lists, numbered lines)
    into safe HTML + Table of Contents items + extracted Last Updated date.
    Never trusts raw HTML from DB (escapes everything before formatting).
    """
    content = _substitute_business_placeholders(raw_content or "", business=business)
    lines = content.replace("\r\n", "\n").replace("\r", "\n").split("\n")

    html_parts = []
    toc = []
    last_updated = ""
    in_list = False
    list_tag = "ul"
    first_heading_skipped = False
    seen_slugs = set()

    def _close_list():
        nonlocal in_list
        if in_list:
            html_parts.append(f"</{list_tag}>")
            in_list = False

    def _unique_id(heading_text: str) -> str:
        m_num = re.match(r"^(\d+)\.", heading_text.strip())
        if m_num:
            base = m_num.group(1)
        else:
            base = slugify(re.sub(r"^\d+\.\s*", "", heading_text), allow_unicode=False)
            if not base:
                base = slugify(re.sub(r"^\d+\.\s*", "", heading_text), allow_unicode=True) or "section"
        candidate = f"sec-{base}"
        idx = 2
        while candidate in seen_slugs:
            candidate = f"sec-{base}-{idx}"
            idx += 1
        seen_slugs.add(candidate)
        return candidate

    def _norm_heading(txt: str) -> str:
        cleaned = re.sub(r"\([^)]*\)", "", txt or "")
        return re.sub(r"\s+", " ", cleaned.strip().lower().replace("&", "and").replace("एवं", "और"))

    norm_title = _norm_heading(page_title)

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            _close_list()
            continue

        # Horizontal rule
        if re.fullmatch(r"(-{3,}|\*{3,})", line):
            _close_list()
            html_parts.append('<hr class="legal-divider">')
            continue

        # Extract "Last Updated: ..." or Hindi "अंतिम अपडेट: ..." cleanly for banner badge
        m_updated = re.match(
            r"^\*{0,2}(?:Last\s+Updated|अंतिम\s+अपडेट)\s*[:：]\s*([^*]+?)\*{0,2}$",
            line,
            flags=re.IGNORECASE,
        )
        if m_updated and not last_updated:
            _close_list()
            last_updated = m_updated.group(1).strip()
            continue

        # Headings (#, ##, ###, ####)
        m_h = re.match(r"^(#{1,4})\s+(.+)$", line)
        if m_h:
            _close_list()
            level = len(m_h.group(1))
            h_text = m_h.group(2).strip()
            norm_h = _norm_heading(h_text)
            # Skip duplicate top-level "# Privacy Policy" / "# नियम और शर्तें" already shown in banner
            if not first_heading_skipped and level <= 2 and (norm_h == norm_title or level == 1):
                first_heading_skipped = True
                continue
            first_heading_skipped = True

            # Skip standalone empty contact placeholders like "Website: [Your Website URL]"? Handled below
            sec_id = _unique_id(h_text)
            if level <= 3:
                toc.append({"id": sec_id, "label": h_text})
            tag = "h2" if level <= 3 else "h3"
            cls = "legal-section-heading" if level <= 3 else "legal-sub-heading"
            html_parts.append(f'<{tag} id="{sec_id}" class="{cls}">{_format_inline(h_text)}</{tag}>')
            continue

        # Bullet list item (- or *)
        m_ul = re.match(r"^[-*]\s+(.+)$", line)
        if m_ul:
            if not in_list or list_tag != "ul":
                _close_list()
                list_tag = "ul"
                html_parts.append('<ul class="legal-list">')
                in_list = True
            html_parts.append(f"<li>{_format_inline(m_ul.group(1).strip())}</li>")
            continue

        # Ordered list item (only if short sub-point like "1. foo" inside body, not section heading)
        m_ol = re.match(r"^(\d+)\.\s+(.+)$", line)
        if m_ol and not re.match(r"^\d+\.\s+[A-Z][^:.]{0,45}$", line):
            if not in_list or list_tag != "ol":
                _close_list()
                list_tag = "ol"
                html_parts.append('<ol class="legal-list">')
                in_list = True
            html_parts.append(f"<li>{_format_inline(m_ol.group(2).strip())}</li>")
            continue

        _close_list()

        # Skip unresolved "[Your Website URL]" or Hindi "[आपकी वेबसाइट का URL]" lines cleanly
        if re.search(r"\[(?:Your\s+[A-Za-z\s]+|आपक[ाी]\s+[^\]]+)\]", line):
            continue

        # Standalone bold subheading line (e.g., "**Personal Information**")
        m_sub = re.fullmatch(r"\*\*([^*]+)\*\*", line)
        if m_sub:
            inner = m_sub.group(1).strip()
            inner_l = inner.lower()
            # Keep tagline/business title styled subtly instead of big heading
            if (
                inner_l in {"solar heights", "go with the sun"}
                or "go with the sun" in inner_l
                or "सूर्य के साथ" in inner
            ):
                html_parts.append(f'<p class="legal-tagline-line">{escape(inner)}</p>')
            else:
                html_parts.append(f'<h4 class="legal-sub-heading">{escape(inner)}</h4>')
            continue

        # Auto-link key/value contact lines (English & Hindi)
        m_kv = re.match(
            r"^\*{0,2}(Email|Phone|Website|Address|ईमेल|फ़ोन|फोन|वेबसाइट|पता)\*{0,2}\s*[:：]\s*(.+)$",
            line,
            flags=re.IGNORECASE,
        )
        if m_kv:
            raw_key = m_kv.group(1)
            key = raw_key.title() if raw_key.isascii() else raw_key
            key_l = raw_key.lower()
            val = m_kv.group(2).strip().strip("*")
            if key_l in {"email", "ईमेल"} and "@" in val:
                val_html = f'<a href="mailto:{escape(val)}">{escape(val)}</a>'
            elif key_l in {"phone", "फ़ोन", "फोन"}:
                tel_clean = re.sub(r"[^\d+]", "", val)
                val_html = f'<a href="tel:{escape(tel_clean)}">{escape(val)}</a>'
            elif key_l in {"website", "वेबसाइट"} and val.startswith(("http://", "https://")):
                val_html = f'<a href="{escape(val)}" target="_blank" rel="noopener noreferrer">{escape(val)}</a>'
            else:
                val_html = escape(val)
            html_parts.append(f'<p class="legal-contact-line"><strong>{escape(key)}:</strong> {val_html}</p>')
            continue

        html_parts.append(f"<p>{_format_inline(line)}</p>")

    _close_list()

    return {
        "html": mark_safe("\n".join(html_parts)),
        "toc": toc,
        "last_updated": last_updated,
    }
