from decimal import Decimal
from django import forms

from apps.accounts.models import User
from apps.cms.models import Product, Service
from apps.core.translations import normalize_lang, tr
from apps.core.utils import normalize_indian_phone
from .models import ContactEnquiry, FollowUp, Lead, LeadNote


class HoneypotMixin(forms.Form):
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={"class": "d-none", "tabindex": "-1", "autocomplete": "off"}),
    )

    def clean_website(self):
        val = self.cleaned_data.get("website", "")
        if val:
            raise forms.ValidationError("Spam submission detected.")
        return val


class PublicContactForm(HoneypotMixin, forms.ModelForm):
    class Meta:
        model = ContactEnquiry
        fields = ["customer_name", "phone", "email", "subject", "message"]
        widgets = {
            "customer_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Your Full Name"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "10-digit Mobile Number"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Email Address (Optional)"}),
            "subject": forms.TextInput(attrs={"class": "form-control", "placeholder": "How can we help?"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Write your enquiry details..."}),
        }

    def __init__(self, *args, lang="en", **kwargs):
        super().__init__(*args, **kwargs)
        code = normalize_lang(lang)
        self.fields["customer_name"].widget.attrs["placeholder"] = tr("ph_full_name", code)
        self.fields["phone"].widget.attrs["placeholder"] = tr("ph_phone", code)
        self.fields["email"].widget.attrs["placeholder"] = tr("ph_email", code)
        self.fields["subject"].widget.attrs["placeholder"] = tr("ph_subject", code)
        self.fields["message"].widget.attrs["placeholder"] = tr("ph_message", code)


class PublicQuoteForm(HoneypotMixin, forms.ModelForm):
    class Meta:
        model = Lead
        fields = [
            "customer_name", "phone", "email", "city", "address", "customer_category",
            "monthly_electricity_bill", "monthly_consumption_kwh", "required_capacity_kw",
            "interested_service", "message",
        ]
        widgets = {
            "customer_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Your Full Name"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "10-digit Mobile Number"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Email Address (Optional)"}),
            "city": forms.TextInput(attrs={"class": "form-control", "placeholder": "City / Village"}),
            "address": forms.Textarea(attrs={"class": "form-control", "rows": 2, "placeholder": "Installation Address (Optional)"}),
            "customer_category": forms.Select(attrs={"class": "form-select"}),
            "monthly_electricity_bill": forms.NumberInput(attrs={"class": "form-control", "placeholder": "e.g., 3500", "step": "0.01", "min": "0"}),
            "monthly_consumption_kwh": forms.NumberInput(attrs={"class": "form-control", "placeholder": "e.g., 450", "step": "0.01", "min": "0"}),
            "required_capacity_kw": forms.NumberInput(attrs={"class": "form-control", "placeholder": "e.g., 5", "step": "0.5", "min": "0"}),
            "interested_service": forms.Select(attrs={"class": "form-select"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Any roof details, backup requirements, or questions..."}),
        }

    def __init__(self, *args, lang="en", **kwargs):
        super().__init__(*args, **kwargs)
        code = normalize_lang(lang)
        self.fields["customer_name"].widget.attrs["placeholder"] = tr("ph_full_name", code)
        self.fields["phone"].widget.attrs["placeholder"] = tr("ph_phone", code)
        self.fields["email"].widget.attrs["placeholder"] = tr("ph_email", code)
        self.fields["city"].widget.attrs["placeholder"] = tr("ph_city", code)
        self.fields["address"].widget.attrs["placeholder"] = tr("ph_address", code)
        self.fields["message"].widget.attrs["placeholder"] = tr("ph_quote_msg", code)
        if code == "hi":
            self.fields["monthly_electricity_bill"].widget.attrs["placeholder"] = tr("calc_ph_bill", "hi")
            self.fields["monthly_consumption_kwh"].widget.attrs["placeholder"] = tr("calc_ph_units", "hi")
            self.fields["required_capacity_kw"].widget.attrs["placeholder"] = "जैसे 5"
            self.fields["customer_category"].choices = [
                ("residential", tr("cat_residential", "hi")),
                ("commercial", tr("cat_commercial", "hi")),
                ("industrial", tr("cat_industrial", "hi")),
                ("agricultural", tr("cat_agricultural", "hi")),
                ("other", tr("cat_other", "hi")),
            ]
            svc_field = self.fields.get("interested_service")
            if svc_field is not None:
                svc_field.label_from_instance = lambda obj: (obj.title_hi.strip() if obj.title_hi and obj.title_hi.strip() else obj.title)


class WhatsAppEnquiryForm(HoneypotMixin):
    REQUIREMENT_CHOICES = [
        ("", "-- Select Requirement (Optional) --"),
        ("Residential Solar", "Residential Solar"),
        ("Commercial Solar", "Commercial Solar"),
        ("Industrial Solar", "Industrial Solar"),
        ("Solar Panel", "Solar Panel"),
        ("Solar Installation", "Solar Installation"),
        ("Solar Maintenance", "Solar Maintenance"),
        ("Solar Calculator Enquiry", "Solar Calculator Enquiry"),
        ("Other", "Other"),
    ]

    customer_name = forms.CharField(max_length=150, required=True)
    phone = forms.CharField(max_length=25, required=True)
    requirement = forms.ChoiceField(choices=REQUIREMENT_CHOICES, required=False)
    interested_service = forms.ModelChoiceField(
        queryset=Service.objects.filter(is_published=True),
        required=False,
    )
    interested_product = forms.ModelChoiceField(
        queryset=Product.objects.filter(is_published=True),
        required=False,
    )
    required_capacity_kw = forms.DecimalField(
        max_digits=8,
        decimal_places=2,
        required=False,
        min_value=Decimal("0.10"),
        max_value=Decimal("100000.00"),
    )
    source_page_url = forms.CharField(max_length=500, required=False)
    source_page_title = forms.CharField(max_length=200, required=False)
    submission_token = forms.CharField(max_length=64, required=False)

    def __init__(self, *args, lang="en", **kwargs):
        super().__init__(*args, **kwargs)
        self._lang = normalize_lang(lang)

    def clean_customer_name(self):
        val = (self.cleaned_data.get("customer_name") or "").strip()
        if len(val) < 2:
            raise forms.ValidationError(tr("wa_err_name", self._lang))
        return val

    def clean_phone(self):
        raw = self.cleaned_data.get("phone") or ""
        normalized = normalize_indian_phone(raw)
        if not normalized:
            raise forms.ValidationError(tr("wa_err_phone", self._lang))
        return normalized

    def clean_requirement(self):
        return (self.cleaned_data.get("requirement") or "").strip()

    def clean_source_page_title(self):
        return (self.cleaned_data.get("source_page_title") or "").strip()[:200]

    def clean_submission_token(self):
        val = (self.cleaned_data.get("submission_token") or "").strip()
        if not val:
            return None
        return val[:64]


class LeadAdminForm(forms.ModelForm):
    class Meta:
        model = Lead
        fields = [
            "customer_name", "phone", "email", "address", "city", "customer_category",
            "language", "enquiry_type", "monthly_electricity_bill", "monthly_consumption_kwh", "required_capacity_kw",
            "interested_service", "interested_product", "message", "enquiry_source",
            "assigned_to", "status", "next_follow_up_date",
        ]
        widgets = {
            "next_follow_up_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "address": forms.Textarea(attrs={"class": "form-control", "rows": 2}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["assigned_to"].queryset = User.objects.filter(
            is_active=True,
            role__in=[User.Role.SUPER_ADMIN, User.Role.ADMIN, User.Role.SALES_STAFF],
        )
        for name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.setdefault("class", "form-select")
            elif not isinstance(field.widget, (forms.Textarea, forms.DateInput)):
                field.widget.attrs.setdefault("class", "form-control")


class LeadStatusUpdateForm(forms.ModelForm):
    class Meta:
        model = Lead
        fields = ["status", "assigned_to", "next_follow_up_date"]
        widgets = {
            "status": forms.Select(attrs={"class": "form-select"}),
            "assigned_to": forms.Select(attrs={"class": "form-select"}),
            "next_follow_up_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

    def __init__(self, *args, allow_assign=True, **kwargs):
        super().__init__(*args, **kwargs)
        if allow_assign:
            self.fields["assigned_to"].queryset = User.objects.filter(
                is_active=True,
                role__in=[User.Role.SUPER_ADMIN, User.Role.ADMIN, User.Role.SALES_STAFF],
            )
        else:
            self.fields.pop("assigned_to", None)


class LeadNoteForm(forms.ModelForm):
    class Meta:
        model = LeadNote
        fields = ["note"]
        widgets = {
            "note": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Add internal follow-up note..."}),
        }


class FollowUpForm(forms.ModelForm):
    class Meta:
        model = FollowUp
        fields = ["due_date", "due_time", "remarks", "assigned_to"]
        widgets = {
            "due_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "due_time": forms.TimeInput(attrs={"type": "time", "class": "form-control"}),
            "remarks": forms.TextInput(attrs={"class": "form-control", "placeholder": "Call / site visit / quote follow-up"}),
            "assigned_to": forms.Select(attrs={"class": "form-select"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["assigned_to"].queryset = User.objects.filter(
            is_active=True,
            role__in=[User.Role.SUPER_ADMIN, User.Role.ADMIN, User.Role.SALES_STAFF],
        )
