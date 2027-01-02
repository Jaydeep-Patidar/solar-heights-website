from django import forms
from django.forms import inlineformset_factory

from .models import Quotation, QuotationItem, QuotationPayment, QuotationTemplate, SalesOrder


def _style(form):
    for field in form.fields.values():
        w = field.widget
        if isinstance(w, forms.CheckboxInput):
            w.attrs.setdefault("class", "form-check-input")
        elif isinstance(w, forms.Select):
            w.attrs.setdefault("class", "form-select")
        elif isinstance(w, forms.Textarea):
            w.attrs.setdefault("class", "form-control")
            w.attrs.setdefault("rows", 3)
        else:
            w.attrs.setdefault("class", "form-control")


class QuotationTemplateForm(forms.ModelForm):
    class Meta:
        model = QuotationTemplate
        fields = [
            "prefix", "include_year", "number_padding", "default_validity_days",
            "default_gst_rate", "default_tax_mode", "signature_image",
            "authorized_signatory_name", "authorized_signatory_title", "authorized_signatory_title_hi",
            "default_scope_of_work", "default_scope_of_work_hi",
            "default_payment_terms", "default_payment_terms_hi",
            "default_installation_timeline", "default_installation_timeline_hi",
            "default_warranty_terms", "default_warranty_terms_hi",
            "default_terms_and_conditions", "default_terms_and_conditions_hi",
            "footer_text", "footer_text_hi",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class QuotationForm(forms.ModelForm):
    class Meta:
        model = Quotation
        fields = [
            "lead", "language", "tax_mode",
            "customer_name", "phone", "email", "address", "city",
            "customer_category", "monthly_electricity_bill", "monthly_consumption_kwh",
            "quotation_date", "validity_date", "customer_notes",
            "system_capacity_kw", "panel_wattage", "number_of_panels",
            "inverter_capacity", "system_type", "estimated_monthly_generation",
            "warranty_details", "installation_scope", "technical_notes",
            "additional_discount", "additional_charges", "transportation_charges",
            "advance_payment", "include_pm_surya_ghar", "subsidy_estimate_note",
        ]
        widgets = {
            "quotation_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "validity_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "lead": forms.HiddenInput(),
            "subsidy_estimate_note": forms.Textarea(attrs={"class": "form-control", "rows": 2, "placeholder": "Optional disclaimer/eligibility note (defaults to verified PM Surya Ghar text)."}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)
        if "language" in self.fields:
            self.fields["language"].required = False

    def clean_language(self):
        return self.cleaned_data.get("language") or "en"

    def clean(self):
        cleaned = super().clean()
        q_date = cleaned.get("quotation_date")
        v_date = cleaned.get("validity_date")
        if q_date and v_date and v_date < q_date:
            self.add_error("validity_date", "Validity date cannot be earlier than quotation date.")
        for fname in ("additional_discount", "additional_charges", "transportation_charges", "advance_payment"):
            val = cleaned.get(fname)
            if val is not None and val < 0:
                self.add_error(fname, "Amount cannot be negative.")
        cap = cleaned.get("system_capacity_kw")
        if cap is not None and cap < 0:
            self.add_error("system_capacity_kw", "System capacity cannot be negative.")
        return cleaned


class QuotationItemForm(forms.ModelForm):
    display_order = forms.IntegerField(required=False, initial=0, widget=forms.HiddenInput())

    class Meta:
        model = QuotationItem
        fields = [
            "product", "service", "item_name", "category", "brand", "model_number",
            "description", "quantity", "unit", "unit_price",
            "discount_type", "discount_value", "gst_rate", "display_order",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 1}),
            "quantity": forms.NumberInput(attrs={"class": "form-control form-control-sm item-qty", "step": "0.01", "min": "0"}),
            "unit_price": forms.NumberInput(attrs={"class": "form-control form-control-sm item-price", "step": "0.01", "min": "0"}),
            "discount_value": forms.NumberInput(attrs={"class": "form-control form-control-sm item-disc", "step": "0.01", "min": "0"}),
            "gst_rate": forms.NumberInput(attrs={"class": "form-control form-control-sm item-gst", "step": "0.01", "min": "0", "max": "100"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name == "display_order":
                continue
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.setdefault("class", "form-select form-select-sm")
            elif not isinstance(field.widget, (forms.Textarea, forms.NumberInput)):
                field.widget.attrs.setdefault("class", "form-control form-control-sm")

    def clean_display_order(self):
        val = self.cleaned_data.get("display_order")
        return max(0, int(val)) if val is not None else 0

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("DELETE"):
            return cleaned
        qty = cleaned.get("quantity")
        price = cleaned.get("unit_price")
        disc_val = cleaned.get("discount_value")
        disc_type = cleaned.get("discount_type")
        gst = cleaned.get("gst_rate")
        if qty is not None and qty <= 0:
            self.add_error("quantity", "Quantity must be greater than zero.")
        if price is not None and price < 0:
            self.add_error("unit_price", "Unit price cannot be negative.")
        if disc_val is not None and disc_val < 0:
            self.add_error("discount_value", "Discount cannot be negative.")
        if disc_type == "percent" and disc_val is not None and disc_val > 100:
            self.add_error("discount_value", "Percentage discount cannot exceed 100%.")
        if gst is not None and (gst < 0 or gst > 100):
            self.add_error("gst_rate", "GST rate must be between 0% and 100%.")
        return cleaned


QuotationItemFormSet = inlineformset_factory(
    Quotation,
    QuotationItem,
    form=QuotationItemForm,
    extra=1,
    can_delete=True,
    min_num=0,
)


class QuotationPaymentForm(forms.ModelForm):
    class Meta:
        model = QuotationPayment
        fields = ["amount", "payment_date", "method", "reference", "notes"]
        widgets = {
            "payment_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)

    def clean_amount(self):
        amt = self.cleaned_data.get("amount")
        if amt is None or amt <= 0:
            raise forms.ValidationError("Payment amount must be greater than zero.")
        return amt


class SalesOrderStatusForm(forms.ModelForm):
    class Meta:
        model = SalesOrder
        fields = ["status", "notes"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)
