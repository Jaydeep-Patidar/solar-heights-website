import re
from django import forms
from django.core.validators import URLValidator

from .models import (
    BusinessSettings,
    BusinessType,
    EmailSettings,
    GovernmentResource,
    HomepageSection,
    NavigationItem,
    SubsidyContent,
    WebsiteModule,
    WebsiteSEOSettings,
)


def _style_fields(form):
    for name, field in form.fields.items():
        widget = field.widget
        if isinstance(widget, forms.CheckboxInput):
            widget.attrs.setdefault("class", "form-check-input")
        elif isinstance(widget, forms.CheckboxSelectMultiple):
            pass
        elif isinstance(widget, forms.Select):
            widget.attrs.setdefault("class", "form-select")
        elif isinstance(widget, forms.Textarea):
            widget.attrs.setdefault("class", "form-control")
            widget.attrs.setdefault("rows", 3)
        else:
            widget.attrs.setdefault("class", "form-control")


class BusinessSettingsForm(forms.ModelForm):
    google_maps_embed_url = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Paste Google Maps embed URL or full <iframe> code"}),
        help_text="You can paste either the Google Maps embed URL or the full <iframe> embed snippet.",
    )

    class Meta:
        model = BusinessSettings
        fields = [
            "business_name", "tagline", "tagline_hi", "primary_business_type", "enabled_business_types",
            "short_description", "short_description_hi", "about_intro", "about_intro_hi",
            "mission", "mission_hi", "vision", "vision_hi", "values", "values_hi",
            "expertise", "expertise_hi", "service_coverage", "service_coverage_hi",
            "phone_number", "alternate_phone", "whatsapp_number", "email",
            "address", "address_hi", "city", "city_hi", "state", "state_hi", "country", "pincode",
            "business_hours", "business_hours_hi",
            "google_maps_embed_url", "website_url", "gstin", "gstin_verified",
            "facebook_url", "instagram_url", "youtube_url", "linkedin_url", "twitter_url",
            "header_cta_label", "header_cta_label_hi",
            "footer_about_text", "footer_about_text_hi",
            "footer_copyright_text", "footer_copyright_text_hi",
            "whatsapp_default_message", "floating_whatsapp_enabled",
            "privacy_policy", "privacy_policy_hi", "terms_and_conditions", "terms_and_conditions_hi",
            "disclaimer", "disclaimer_hi",
        ]
        widgets = {
            "enabled_business_types": forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style_fields(self)

    def clean_google_maps_embed_url(self):
        raw = (self.cleaned_data.get("google_maps_embed_url") or "").strip()
        if not raw:
            return ""
        if "<iframe" in raw.lower():
            m = re.search(r'src=["\']([^"\']+)["\']', raw, re.IGNORECASE)
            if m:
                raw = m.group(1).strip()
        URLValidator(schemes=["https", "http"])(raw)
        if "google.com/maps" in raw.lower() and "/maps/embed" not in raw.lower():
            raise forms.ValidationError(
                "Regular Google Maps share links are blocked inside iframes. In Google Maps click Share → Embed a map → Copy HTML (or paste the https://www.google.com/maps/embed?... URL)."
            )
        return raw


class BrandingSettingsForm(forms.ModelForm):
    class Meta:
        model = BusinessSettings
        fields = [
            "logo", "favicon", "hero_image", "about_image",
            "primary_color", "secondary_color", "accent_color", "text_color", "background_color",
        ]
        widgets = {
            "primary_color": forms.TextInput(attrs={"type": "color", "class": "form-control form-control-color w-100"}),
            "secondary_color": forms.TextInput(attrs={"type": "color", "class": "form-control form-control-color w-100"}),
            "accent_color": forms.TextInput(attrs={"type": "color", "class": "form-control form-control-color w-100"}),
            "text_color": forms.TextInput(attrs={"type": "color", "class": "form-control form-control-color w-100"}),
            "background_color": forms.TextInput(attrs={"type": "color", "class": "form-control form-control-color w-100"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in ("logo", "favicon", "hero_image", "about_image"):
            self.fields[f].widget.attrs["class"] = "form-control"


class BusinessTypeForm(forms.ModelForm):
    class Meta:
        model = BusinessType
        fields = ["name", "name_hi", "description", "is_custom", "is_active", "display_order"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style_fields(self)


class WebsiteModuleForm(forms.ModelForm):
    class Meta:
        model = WebsiteModule
        fields = ["label", "description", "is_enabled", "show_in_nav", "display_order"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style_fields(self)


class HomepageSectionForm(forms.ModelForm):
    class Meta:
        model = HomepageSection
        fields = [
            "title", "title_hi", "subtitle", "subtitle_hi", "content", "content_hi",
            "cta_text", "cta_text_hi", "cta_url",
            "secondary_cta_text", "secondary_cta_text_hi", "secondary_cta_url",
            "related_module_key", "is_visible", "display_order",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style_fields(self)


class NavigationItemForm(forms.ModelForm):
    class Meta:
        model = NavigationItem
        fields = ["label", "label_hi", "url", "location", "module_key", "open_in_new_tab", "is_visible", "display_order"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style_fields(self)


class SubsidyContentForm(forms.ModelForm):
    CUSTOMER_CAT_CHOICES = [
        ("residential", "Residential"),
        ("commercial", "Commercial (normally NO PM Surya Ghar CFA)"),
        ("industrial", "Industrial (normally NO PM Surya Ghar CFA)"),
        ("agricultural", "Agricultural"),
    ]
    SYS_TYPE_CHOICES = [
        ("on_grid", "On-Grid"),
        ("hybrid", "Hybrid"),
        ("off_grid", "Off-Grid"),
    ]

    eligible_categories_select = forms.MultipleChoiceField(
        choices=CUSTOMER_CAT_CHOICES,
        widget=forms.CheckboxSelectMultiple(),
        required=False,
        label="Eligible Customer Categories",
    )
    eligible_system_types_select = forms.MultipleChoiceField(
        choices=SYS_TYPE_CHOICES,
        widget=forms.CheckboxSelectMultiple(),
        required=False,
        label="Eligible System Types",
    )

    class Meta:
        model = SubsidyContent
        fields = [
            "scheme_name", "scheme_name_hi",
            "heading", "heading_hi",
            "scheme_status",
            "subtitle", "subtitle_hi",
            "show_in_calculator", "show_in_quotations",
            "slab_1_kw_amount", "slab_2_kw_amount", "slab_3_kw_max_amount", "max_subsidy_cap",
            "official_portal_label", "official_portal_label_hi", "official_portal_url",
            "is_scheme_verified", "last_verified_date",
            "vendor_registered_verified", "vendor_registration_number",
            "vendor_registration_name", "vendor_registration_name_hi",
            "vendor_discom_circle", "vendor_discom_circle_hi",
            "vendor_verified_date",
            "overview", "overview_hi",
            "scheme_details", "scheme_details_hi",
            "eligibility_criteria", "eligibility_criteria_hi",
            "required_documents", "required_documents_hi",
            "disclaimer_text", "disclaimer_text_hi",
        ]
        widgets = {
            "last_verified_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "vendor_verified_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style_fields(self)
        if self.instance and self.instance.pk:
            self.fields["eligible_categories_select"].initial = self.instance.eligible_categories_list
            self.fields["eligible_system_types_select"].initial = self.instance.eligible_system_types_list

    def clean(self):
        cleaned = super().clean()
        s1 = cleaned.get("slab_1_kw_amount")
        s2 = cleaned.get("slab_2_kw_amount")
        s3 = cleaned.get("slab_3_kw_max_amount")
        cap = cleaned.get("max_subsidy_cap")
        if s1 is not None and s1 < 0:
            self.add_error("slab_1_kw_amount", "Slab amount cannot be negative.")
        if s2 is not None and s1 is not None and s2 < s1:
            self.add_error("slab_2_kw_amount", "2 kW slab cannot be less than 1 kW slab.")
        if s3 is not None and s2 is not None and s3 < s2:
            self.add_error("slab_3_kw_max_amount", "3+ kW slab cannot be less than 2 kW slab.")
        if cap is not None and cap < 0:
            self.add_error("max_subsidy_cap", "Maximum cap cannot be negative.")

        if cleaned.get("vendor_registered_verified") and not (cleaned.get("vendor_registration_number") or "").strip():
            self.add_error(
                "vendor_registration_number",
                "Vendor registration number is required before marking vendor registration as verified.",
            )

        if cleaned.get("is_scheme_verified"):
            if not cleaned.get("last_verified_date"):
                self.add_error("last_verified_date", "Enter the last verified date before marking scheme as verified.")
            portal = (cleaned.get("official_portal_url") or "").strip()
            if not portal.startswith("https://"):
                self.add_error("official_portal_url", "Official source URL must use HTTPS (e.g., https://pmsuryaghar.gov.in).")

        return cleaned

    def save(self, commit=True):
        obj = super().save(commit=False)
        obj.eligible_categories = ",".join(self.cleaned_data.get("eligible_categories_select") or ["residential"])
        obj.eligible_system_types = ",".join(self.cleaned_data.get("eligible_system_types_select") or ["on_grid", "hybrid"])
        if commit:
            obj.save()
        return obj


class GovernmentResourceForm(forms.ModelForm):
    class Meta:
        model = GovernmentResource
        fields = [
            "title", "title_hi",
            "organization_name", "organization_name_hi",
            "url", "resource_type",
            "description", "description_hi",
            "is_verified", "last_verified_date",
            "is_active", "display_order",
        ]
        widgets = {
            "last_verified_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style_fields(self)

    def clean_url(self):
        url = (self.cleaned_data.get("url") or "").strip()
        if not url.startswith("https://"):
            raise forms.ValidationError("Official government resource URLs must start with https://")
        return url

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("is_verified") and not cleaned.get("last_verified_date"):
            self.add_error("last_verified_date", "Provide the last verified date before marking this resource as verified.")
        return cleaned


class WebsiteSEOSettingsForm(forms.ModelForm):
    class Meta:
        model = WebsiteSEOSettings
        fields = [
            "default_meta_title", "default_meta_title_hi",
            "title_suffix", "title_suffix_hi",
            "default_meta_description", "default_meta_description_hi",
            "default_meta_keywords", "og_image", "canonical_base_url",
            "google_analytics_id", "robots_txt_extra",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style_fields(self)


class EmailSettingsForm(forms.ModelForm):
    class Meta:
        model = EmailSettings
        fields = [
            "is_enabled", "smtp_host", "smtp_port", "smtp_username", "smtp_password",
            "use_tls", "use_ssl", "from_email", "admin_notification_email",
        ]
        widgets = {
            "smtp_password": forms.PasswordInput(render_value=True, attrs={"class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style_fields(self)
