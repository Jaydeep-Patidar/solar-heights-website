import math
from decimal import Decimal, ROUND_HALF_UP

from .models import SolarCalculatorSettings

TWOPLACES = Decimal("0.01")


def _q2(val: Decimal) -> Decimal:
    return val.quantize(TWOPLACES, rounding=ROUND_HALF_UP)


def calculate_solar_estimate(
    *,
    monthly_bill=None,
    tariff_per_unit=None,
    monthly_consumption_kwh=None,
    customer_category: str = "residential",
    system_type: str = "on_grid",
    location: str = "",
    settings_obj: SolarCalculatorSettings | None = None,
) -> dict:
    cfg = settings_obj or SolarCalculatorSettings.get_solo()

    tariff = Decimal(str(tariff_per_unit)) if tariff_per_unit not in (None, "") else cfg.default_electricity_tariff
    if tariff <= 0:
        tariff = cfg.default_electricity_tariff

    bill = Decimal(str(monthly_bill)) if monthly_bill not in (None, "") else None
    consumption = Decimal(str(monthly_consumption_kwh)) if monthly_consumption_kwh not in (None, "") else None

    if consumption is None or consumption <= 0:
        if bill is not None and bill > 0:
            consumption = bill / tariff
        else:
            raise ValueError("Please enter either a valid monthly electricity bill or monthly consumption (units/kWh).")

    if bill is None or bill <= 0:
        bill = consumption * tariff

    efficiency = max(Decimal("0.40"), min(Decimal("1.00"), cfg.system_efficiency_percent / Decimal("100")))
    monthly_gen_per_kw = cfg.avg_daily_generation_per_kw * Decimal(cfg.days_per_month) * efficiency
    if monthly_gen_per_kw <= 0:
        monthly_gen_per_kw = Decimal("100.00")

    raw_capacity_kw = consumption / monthly_gen_per_kw
    # Practical rounding up to nearest 0.5 kW (minimum 1.0 kW)
    recommended_kw = Decimal(str(max(1.0, math.ceil(float(raw_capacity_kw) * 2) / 2)))

    panel_wattage = Decimal(cfg.default_panel_wattage or 540)
    num_panels = max(1, int(math.ceil(float(recommended_kw * Decimal("1000") / panel_wattage))))
    actual_array_kw = _q2((Decimal(num_panels) * panel_wattage) / Decimal("1000"))

    est_monthly_generation = _q2(recommended_kw * monthly_gen_per_kw)
    est_annual_generation = _q2(est_monthly_generation * Decimal("12"))

    cost_map = {
        "residential": cfg.estimated_cost_per_kw_residential,
        "commercial": cfg.estimated_cost_per_kw_commercial,
        "industrial": cfg.estimated_cost_per_kw_industrial,
    }
    base_cost_per_kw = cost_map.get(customer_category, cfg.estimated_cost_per_kw_residential)

    multiplier = Decimal("1.00")
    if system_type == "off_grid":
        multiplier = cfg.off_grid_cost_multiplier
    elif system_type == "hybrid":
        multiplier = cfg.hybrid_cost_multiplier

    est_cost_per_kw = _q2(base_cost_per_kw * multiplier)
    est_installation_cost = _q2(recommended_kw * est_cost_per_kw)

    # Monthly offset cannot realistically exceed current bill if net-metering credits expire
    effective_offset_units = min(est_monthly_generation, consumption)
    est_monthly_savings = _q2(effective_offset_units * tariff)
    annual_gross_savings = est_monthly_savings * Decimal("12")
    annual_maintenance_cost = _q2(est_installation_cost * (cfg.annual_maintenance_percent / Decimal("100")))
    est_annual_savings = _q2(max(Decimal("0.00"), annual_gross_savings - annual_maintenance_cost))

    payback_years = None
    if est_annual_savings > 0:
        payback_years = _q2(est_installation_cost / est_annual_savings)

    roof_area_sqft = int(math.ceil(float(recommended_kw) * cfg.roof_area_sqft_per_kw))

    # Optional separate PM Surya Ghar subsidy estimate — NEVER deducted from installation cost, savings, or payback
    from apps.core.models import SubsidyContent
    from apps.core.subsidy import calculate_pm_surya_ghar_subsidy

    subsidy_cfg = SubsidyContent.get_solo()
    subsidy_calc = calculate_pm_surya_ghar_subsidy(
        capacity_kw=recommended_kw,
        customer_category=customer_category,
        system_type=system_type,
        subsidy_cfg=subsidy_cfg,
    )
    show_subsidy = bool(subsidy_cfg.show_in_calculator or cfg.show_subsidy_estimate)
    subsidy_info = {
        "enabled": show_subsidy,
        "eligible_category": subsidy_calc["is_eligible"],
        "estimated_amount": float(subsidy_calc["estimated_amount"]) if show_subsidy and subsidy_calc["is_eligible"] else None,
        "scheme_name": subsidy_calc["scheme_name"],
        "scheme_name_hi": (subsidy_cfg.scheme_name_hi or "").strip(),
        "scheme_status": subsidy_calc["scheme_status"],
        "scheme_status_display": subsidy_calc["scheme_status_display"],
        "is_scheme_verified": subsidy_calc["is_scheme_verified"],
        "last_verified_date": subsidy_calc["last_verified_date"].isoformat() if subsidy_calc["last_verified_date"] else None,
        "official_portal_url": subsidy_calc["official_portal_url"],
        "rate_summary": subsidy_calc["rate_summary"],
        "eligibility_reason": subsidy_calc["eligibility_reason"],
        "vendor_registered_verified": subsidy_calc["vendor_registered_verified"],
        "vendor_registration_number": subsidy_calc["vendor_registration_number"],
        "note": subsidy_calc["disclaimer"],
    }

    return {
        "inputs": {
            "monthly_bill": float(_q2(bill)),
            "tariff_per_unit": float(_q2(tariff)),
            "monthly_consumption_kwh": float(_q2(consumption)),
            "customer_category": customer_category,
            "system_type": system_type,
            "location": location,
        },
        "recommended_capacity_kw": float(_q2(recommended_kw)),
        "actual_array_kw": float(actual_array_kw),
        "panel_wattage": int(panel_wattage),
        "number_of_panels": num_panels,
        "roof_area_sqft": roof_area_sqft,
        "monthly_generation_kwh": float(est_monthly_generation),
        "annual_generation_kwh": float(est_annual_generation),
        "estimated_cost_per_kw": float(est_cost_per_kw),
        "estimated_installation_cost": float(est_installation_cost),
        "estimated_monthly_savings": float(est_monthly_savings),
        "estimated_annual_maintenance": float(annual_maintenance_cost),
        "estimated_annual_savings": float(est_annual_savings),
        "payback_years": float(payback_years) if payback_years is not None else None,
        "assumptions": {
            "avg_daily_generation_per_kw": float(cfg.avg_daily_generation_per_kw),
            "system_efficiency_percent": float(cfg.system_efficiency_percent),
            "annual_maintenance_percent": float(cfg.annual_maintenance_percent),
            "days_per_month": cfg.days_per_month,
        },
        "subsidy": subsidy_info,
        "disclaimer": cfg.disclaimer_text,
    }
