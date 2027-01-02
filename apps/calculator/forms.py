from django import forms

from apps.core.translations import normalize_lang, tr
from .models import SolarCalculatorSettings


class SolarCalculatorInputForm(forms.Form):
    CATEGORY_CHOICES = [
        ("residential", "Residential"),
        ("commercial", "Commercial"),
        ("industrial", "Industrial"),
    ]
    SYSTEM_TYPE_CHOICES = [
        ("on_grid", "On-Grid (Grid-Tied)"),
        ("off_grid", "Off-Grid (With Battery)"),
        ("hybrid", "Hybrid (Grid + Battery)"),
    ]

    monthly_bill = forms.DecimalField(
        required=False,
        min_value=0,
        decimal_places=2,
        widget=forms.NumberInput(attrs={"class": "form-control", "placeholder": "e.g., 3500", "step": "100"}),
        label="Monthly Electricity Bill (₹)",
    )
    monthly_consumption_kwh = forms.DecimalField(
        required=False,
        min_value=0,
        decimal_places=2,
        widget=forms.NumberInput(attrs={"class": "form-control", "placeholder": "e.g., 450", "step": "10"}),
        label="Monthly Electricity Consumption (Units / kWh)",
    )
    tariff_per_unit = forms.DecimalField(
        required=False,
        min_value=0.1,
        decimal_places=2,
        widget=forms.NumberInput(attrs={"class": "form-control", "step": "0.25"}),
        label="Electricity Tariff per Unit (₹/kWh)",
    )
    customer_category = forms.ChoiceField(
        choices=CATEGORY_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
        label="Customer Category",
    )
    system_type = forms.ChoiceField(
        choices=SYSTEM_TYPE_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
        label="Solar System Type",
    )
    location = forms.CharField(
        required=False,
        max_length=120,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "City / Town (Optional)"}),
        label="Location (Optional)",
    )

    def __init__(self, *args, lang="en", **kwargs):
        super().__init__(*args, **kwargs)
        self._lang = normalize_lang(lang)
        if self._lang == "hi":
            self.fields["monthly_bill"].widget.attrs["placeholder"] = tr("calc_ph_bill", "hi")
            self.fields["monthly_consumption_kwh"].widget.attrs["placeholder"] = tr("calc_ph_units", "hi")
            self.fields["location"].widget.attrs["placeholder"] = tr("calc_ph_city", "hi")
            self.fields["customer_category"].choices = [
                ("residential", tr("cat_residential", "hi")),
                ("commercial", tr("cat_commercial", "hi")),
                ("industrial", tr("cat_industrial", "hi")),
            ]
            self.fields["system_type"].choices = [
                ("on_grid", tr("sys_on_grid_long", "hi")),
                ("off_grid", tr("sys_off_grid_long", "hi")),
                ("hybrid", tr("sys_hybrid_long", "hi")),
            ]

    def clean(self):
        cleaned = super().clean()
        bill = cleaned.get("monthly_bill")
        units = cleaned.get("monthly_consumption_kwh")
        if (bill is None or bill <= 0) and (units is None or units <= 0):
            raise forms.ValidationError(tr("calc_err_required", self._lang))
        return cleaned


class SolarCalculatorSettingsForm(forms.ModelForm):
    class Meta:
        model = SolarCalculatorSettings
        fields = [
            "avg_daily_generation_per_kw",
            "days_per_month",
            "estimated_cost_per_kw_residential",
            "estimated_cost_per_kw_commercial",
            "estimated_cost_per_kw_industrial",
            "off_grid_cost_multiplier",
            "hybrid_cost_multiplier",
            "default_electricity_tariff",
            "system_efficiency_percent",
            "default_panel_wattage",
            "annual_maintenance_percent",
            "roof_area_sqft_per_kw",
            "show_subsidy_estimate",
            "subsidy_up_to_2kw_per_kw",
            "subsidy_2_to_3kw_additional",
            "subsidy_max_cap",
            "subsidy_note",
            "subsidy_note_hi",
            "disclaimer_text",
            "disclaimer_text_hi",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault("class", "form-check-input")
            elif isinstance(field.widget, forms.Textarea):
                field.widget.attrs.setdefault("class", "form-control")
                field.widget.attrs.setdefault("rows", 3)
            else:
                field.widget.attrs.setdefault("class", "form-control")
