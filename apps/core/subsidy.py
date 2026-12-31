from decimal import Decimal, ROUND_HALF_UP

TWOPLACES = Decimal("0.01")
OFFICIAL_PM_SURYA_GHAR_URL = "https://pmsuryaghar.gov.in"


def _q2(val) -> Decimal:
    return Decimal(str(val or "0")).quantize(TWOPLACES, rounding=ROUND_HALF_UP)


def calculate_pm_surya_ghar_subsidy(
    capacity_kw,
    customer_category: str = "residential",
    system_type: str = "on_grid",
    subsidy_cfg=None,
) -> dict:
    """
    Single source of truth for PM Surya Ghar CFA estimation.
    Always kept strictly separate from system cost, quotation totals, and payable amounts.
    """
    from .models import SubsidyContent

    cfg = subsidy_cfg or SubsidyContent.get_solo()

    try:
        cap = Decimal(str(capacity_kw or "0"))
    except Exception:
        cap = Decimal("0")
    if cap < 0:
        cap = Decimal("0")

    category = (customer_category or "").strip().lower()
    sys_type = (system_type or "").strip().lower()

    slab_1 = _q2(cfg.slab_1_kw_amount)
    slab_2 = _q2(cfg.slab_2_kw_amount)
    slab_3 = _q2(cfg.slab_3_kw_max_amount)
    hard_cap = _q2(cfg.max_subsidy_cap) if cfg.max_subsidy_cap and cfg.max_subsidy_cap > 0 else slab_3
    effective_max = min(slab_3, hard_cap)

    eligible_cats = cfg.eligible_categories_list or ["residential"]
    eligible_types = cfg.eligible_system_types_list or ["on_grid", "hybrid"]

    # Hard business rule: No PM Surya Ghar CFA for commercial or industrial customers
    if category in {"commercial", "industrial"}:
        is_eligible = False
        est_amount = Decimal("0.00")
        eligibility_reason = (
            f"No PM Surya Ghar CFA is applicable for {category.title()} customers. "
            "Subsidy applies only to eligible residential rooftop connections."
        )
    elif category not in eligible_cats:
        is_eligible = False
        est_amount = Decimal("0.00")
        eligibility_reason = f"Customer category '{category.title() or 'Unknown'}' is not eligible under current configured scheme rules."
    elif sys_type not in eligible_types:
        is_eligible = False
        est_amount = Decimal("0.00")
        eligibility_reason = (
            f"System type '{sys_type.replace('_', '-').title()}' is not eligible under current configured "
            "PM Surya Ghar rules (typically grid-connected / eligible hybrid rooftop systems)."
        )
    elif cap <= 0:
        is_eligible = True
        est_amount = Decimal("0.00")
        eligibility_reason = "Enter a valid positive solar system capacity (kW) to estimate eligible residential subsidy."
    else:
        is_eligible = True
        if cap <= Decimal("1"):
            raw_amt = cap * slab_1
            slab_note = f"Pro-rata within first 1 kW slab (₹{int(slab_1):,}/kW)."
        elif cap <= Decimal("2"):
            raw_amt = slab_1 + (cap - Decimal("1")) * max(Decimal("0"), slab_2 - slab_1)
            slab_note = f"First 1 kW: ₹{int(slab_1):,} + additional {cap - Decimal('1'):.2f} kW within 2 kW slab."
        elif cap < Decimal("3"):
            raw_amt = slab_2 + (cap - Decimal("2")) * max(Decimal("0"), slab_3 - slab_2)
            slab_note = f"First 2 kW: ₹{int(slab_2):,} + additional {cap - Decimal('2'):.2f} kW within 3 kW slab."
        else:
            raw_amt = slab_3
            slab_note = f"3 kW and above qualifies for maximum residential CFA cap of ₹{int(effective_max):,}."

        est_amount = _q2(min(max(Decimal("0.00"), raw_amt), effective_max))
        eligibility_reason = (
            f"Indicative estimate for eligible {category.title()} {sys_type.replace('_', '-').title()} "
            f"system ({cap:.2f} kW). {slab_note}"
        )

    vendor_info = cfg.verified_vendor_info

    return {
        "scheme_name": cfg.scheme_name or "PM Surya Ghar: Muft Bijli Yojana",
        "scheme_status": cfg.scheme_status,
        "scheme_status_display": cfg.get_scheme_status_display(),
        "is_scheme_verified": bool(cfg.is_scheme_verified),
        "last_verified_date": cfg.last_verified_date,
        "official_portal_url": cfg.official_portal_url or OFFICIAL_PM_SURYA_GHAR_URL,
        "official_portal_label": cfg.official_portal_label or "PM Surya Ghar Official Portal",
        "show_in_calculator": bool(cfg.show_in_calculator),
        "show_in_quotations": bool(cfg.show_in_quotations),
        "is_eligible": is_eligible,
        "estimated_amount": est_amount,
        "rate_summary": cfg.get_slab_summary(),
        "slab_1_kw_amount": slab_1,
        "slab_2_kw_amount": slab_2,
        "slab_3_kw_max_amount": effective_max,
        "eligibility_reason": eligibility_reason,
        "vendor_registered_verified": vendor_info is not None,
        "vendor_registration_number": vendor_info["registration_number"] if vendor_info else "",
        "vendor_discom_circle": vendor_info["discom_circle"] if vendor_info else "",
        "disclaimer": cfg.disclaimer_text,
    }
