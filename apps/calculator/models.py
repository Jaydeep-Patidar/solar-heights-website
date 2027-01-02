from decimal import Decimal
from django.db import models

from apps.core.models import SingletonModel


class SolarCalculatorSettings(SingletonModel):
    avg_daily_generation_per_kw = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=Decimal("4.00"),
        help_text="Estimated average kWh generated per kW per day.",
    )
    days_per_month = models.PositiveSmallIntegerField(default=30)
    estimated_cost_per_kw_residential = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("55000.00"),
        help_text="Indicative installation cost per kW (₹) for residential systems.",
    )
    estimated_cost_per_kw_commercial = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("50000.00"),
        help_text="Indicative installation cost per kW (₹) for commercial systems.",
    )
    estimated_cost_per_kw_industrial = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("45000.00"),
        help_text="Indicative installation cost per kW (₹) for industrial systems.",
    )
    off_grid_cost_multiplier = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal("1.25"),
        help_text="Multiplier applied to base cost for off-grid (battery) systems.",
    )
    hybrid_cost_multiplier = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal("1.35"),
        help_text="Multiplier applied to base cost for hybrid systems.",
    )
    default_electricity_tariff = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=Decimal("8.00"),
        help_text="Default tariff per kWh/unit (₹).",
    )
    system_efficiency_percent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal("85.00"),
        help_text="Realistic system efficiency factor (%).",
    )
    default_panel_wattage = models.PositiveIntegerField(
        default=540,
        help_text="Default wattage of a single solar panel (W).",
    )
    annual_maintenance_percent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal("1.00"),
        help_text="Estimated annual maintenance cost as % of installation cost.",
    )
    roof_area_sqft_per_kw = models.PositiveIntegerField(
        default=100,
        help_text="Approximate shade-free roof area needed per kW (sq. ft.).",
    )

    # Optional subsidy estimate (strictly separate from savings calculations)
    show_subsidy_estimate = models.BooleanField(
        default=False,
        help_text="Enable ONLY after verifying current official residential subsidy rules.",
    )
    subsidy_note = models.TextField(
        blank=True,
        default="Subsidy eligibility and amounts depend strictly on verified government rules, DISCOM approvals, and residential category criteria. Subsidy is not automatically deducted from savings estimates.",
    )
    subsidy_note_hi = models.TextField(
        blank=True,
        default="",
        verbose_name="Subsidy Note (Hindi)",
    )
    subsidy_up_to_2kw_per_kw = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    subsidy_2_to_3kw_additional = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    subsidy_max_cap = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))

    disclaimer_text = models.TextField(
        default="These calculations are estimates only. Actual generation, savings, installation cost, and payback depend on location, roof direction, shading, electricity tariff, equipment, system design, and actual performance."
    )
    disclaimer_text_hi = models.TextField(
        blank=True,
        default="",
        verbose_name="Disclaimer Text (Hindi)",
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Solar Calculator Settings"
        verbose_name_plural = "Solar Calculator Settings"

    def __str__(self):
        return "Solar Calculator Settings"
