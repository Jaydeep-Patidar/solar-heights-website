from django.core.cache import cache
from django.db import models
from django.utils.text import slugify

from .validators import validate_hex_color, validate_image_file, validate_phone_number


class SingletonModel(models.Model):
    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
        cache.delete(f"singleton_{self.__class__.__name__}")

    def delete(self, *args, **kwargs):
        # Prevent accidental deletion of singleton configuration records
        pass

    @classmethod
    def get_solo(cls):
        cache_key = f"singleton_{cls.__name__}"
        obj = cache.get(cache_key)
        if obj is None:
            obj, _ = cls.objects.get_or_create(pk=1)
            cache.set(cache_key, obj, 300)
        return obj


class BusinessType(models.Model):
    name = models.CharField(max_length=120, unique=True)
    name_hi = models.CharField(max_length=120, blank=True, default="", verbose_name="Name (Hindi)")
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    description = models.TextField(blank=True)
    is_custom = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Business Type"
        verbose_name_plural = "Business Types"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class BusinessSettings(SingletonModel):
    # Identity
    business_name = models.CharField(max_length=200, default="[BUSINESS NAME]")
    tagline = models.CharField(
        max_length=255,
        blank=True,
        default="Reliable Solar Energy Solutions for Homes, Businesses & Industry",
    )
    tagline_hi = models.CharField(max_length=255, blank=True, default="", verbose_name="Tagline (Hindi)")
    primary_business_type = models.ForeignKey(
        BusinessType,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="primary_for_settings",
    )
    enabled_business_types = models.ManyToManyField(
        BusinessType,
        blank=True,
        related_name="enabled_in_settings",
    )
    short_description = models.TextField(
        blank=True,
        default="Providing solar products, consultation, and installation assistance tailored to residential, commercial, and industrial energy needs.",
    )
    short_description_hi = models.TextField(blank=True, default="", verbose_name="Short Description (Hindi)")
    about_intro = models.TextField(blank=True)
    about_intro_hi = models.TextField(blank=True, default="", verbose_name="About Intro (Hindi)")
    mission = models.TextField(blank=True)
    mission_hi = models.TextField(blank=True, default="", verbose_name="Mission (Hindi)")
    vision = models.TextField(blank=True)
    vision_hi = models.TextField(blank=True, default="", verbose_name="Vision (Hindi)")
    values = models.TextField(blank=True, help_text="Enter one value per line or short paragraphs.")
    values_hi = models.TextField(blank=True, default="", verbose_name="Values (Hindi)")
    expertise = models.TextField(blank=True)
    expertise_hi = models.TextField(blank=True, default="", verbose_name="Expertise (Hindi)")
    service_coverage = models.CharField(
        max_length=255,
        blank=True,
        default="Dholana, Barnagar Road & surrounding regions of Madhya Pradesh",
    )
    service_coverage_hi = models.CharField(max_length=255, blank=True, default="", verbose_name="Service Coverage (Hindi)")

    # Branding & Theme
    logo = models.ImageField(upload_to="branding/", blank=True, null=True, validators=[validate_image_file])
    favicon = models.ImageField(upload_to="branding/", blank=True, null=True, validators=[validate_image_file])
    about_image = models.ImageField(upload_to="branding/", blank=True, null=True, validators=[validate_image_file])
    hero_image = models.ImageField(upload_to="branding/", blank=True, null=True, validators=[validate_image_file])

    primary_color = models.CharField(max_length=7, default="#0B3D5E", validators=[validate_hex_color])
    secondary_color = models.CharField(max_length=7, default="#F4B400", validators=[validate_hex_color])
    accent_color = models.CharField(max_length=7, default="#1B6B50", validators=[validate_hex_color])
    text_color = models.CharField(max_length=7, default="#1F2937", validators=[validate_hex_color])
    background_color = models.CharField(max_length=7, default="#FFFFFF", validators=[validate_hex_color])

    # Contact Information
    phone_number = models.CharField(max_length=25, default="8959229474", validators=[validate_phone_number])
    alternate_phone = models.CharField(max_length=25, blank=True)
    whatsapp_number = models.CharField(max_length=25, default="8959229474", validators=[validate_phone_number])
    email = models.EmailField(blank=True, help_text="Leave blank until official business email is available.")
    address = models.TextField(default="Dholana, Barnagar Road, Madhya Pradesh, India")
    address_hi = models.TextField(blank=True, default="", verbose_name="Address (Hindi)")
    city = models.CharField(max_length=100, default="Dholana")
    city_hi = models.CharField(max_length=100, blank=True, default="", verbose_name="City (Hindi)")
    state = models.CharField(max_length=100, default="Madhya Pradesh")
    state_hi = models.CharField(max_length=100, blank=True, default="", verbose_name="State (Hindi)")
    country = models.CharField(max_length=100, default="India")
    pincode = models.CharField(max_length=12, blank=True)
    business_hours = models.CharField(max_length=200, default="Mon - Sat: 9:00 AM - 7:00 PM")
    business_hours_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Business Hours (Hindi)")
    google_maps_embed_url = models.URLField(max_length=1000, blank=True, help_text="Paste the Google Maps iframe src URL.")
    website_url = models.URLField(blank=True, help_text="Will be updated when client domain is active.")

    # Verified Tax Info (only display when verified)
    gstin = models.CharField(max_length=20, blank=True, help_text="Enter only if registered and verified.")
    gstin_verified = models.BooleanField(default=False, help_text="Only display GSTIN on website/PDF when checked.")

    # Social Links
    facebook_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)

    # Header & Footer
    header_cta_label = models.CharField(max_length=50, default="Get a Quote")
    header_cta_label_hi = models.CharField(max_length=50, blank=True, default="", verbose_name="Header CTA Label (Hindi)")
    footer_about_text = models.TextField(blank=True)
    footer_about_text_hi = models.TextField(blank=True, default="", verbose_name="Footer About Text (Hindi)")
    footer_copyright_text = models.CharField(max_length=255, blank=True)
    footer_copyright_text_hi = models.CharField(max_length=255, blank=True, default="", verbose_name="Footer Copyright Text (Hindi)")
    whatsapp_default_message = models.CharField(
        max_length=300,
        default="Hello, I would like to enquire about solar solutions.",
    )
    floating_whatsapp_enabled = models.BooleanField(default=True)

    # Legal Pages (editable)
    privacy_policy = models.TextField(blank=True)
    privacy_policy_hi = models.TextField(blank=True, default="", verbose_name="Privacy Policy (Hindi)")
    terms_and_conditions = models.TextField(blank=True)
    terms_and_conditions_hi = models.TextField(blank=True, default="", verbose_name="Terms & Conditions (Hindi)")
    disclaimer = models.TextField(blank=True)
    disclaimer_hi = models.TextField(blank=True, default="", verbose_name="Disclaimer (Hindi)")

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Business Settings"
        verbose_name_plural = "Business Settings"

    def __str__(self):
        return self.business_name

    @property
    def verified_gstin(self) -> str:
        return self.gstin.strip() if self.gstin_verified and self.gstin.strip() else ""

    @property
    def business_type_label(self) -> str:
        return self.primary_business_type.name if self.primary_business_type else "Solar Business"


class WebsiteModule(models.Model):
    MODULE_KEYS = [
        ("services", "Services"),
        ("products", "Products"),
        ("projects", "Projects / Gallery"),
        ("calculator", "Solar Calculator"),
        ("subsidy", "Government Subsidy"),
        ("testimonials", "Testimonials"),
        ("faqs", "FAQs"),
        ("quote", "Get a Quote"),
        ("contact", "Contact Us"),
        ("leads", "Lead CRM"),
        ("quotations", "Quotation System"),
        ("orders", "Order Management"),
    ]

    key = models.CharField(max_length=50, unique=True, choices=MODULE_KEYS)
    label = models.CharField(max_length=100)
    description = models.CharField(max_length=255, blank=True)
    is_enabled = models.BooleanField(default=True)
    show_in_nav = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "label"]
        verbose_name = "Website Module"
        verbose_name_plural = "Website Modules"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        cache.delete("enabled_modules_map")

    def __str__(self):
        return f"{self.label} ({'Enabled' if self.is_enabled else 'Disabled'})"


class HomepageSection(models.Model):
    SECTION_TYPES = [
        ("hero", "Hero Banner"),
        ("segments", "Customer Segments (Residential / Commercial / Industrial)"),
        ("about_intro", "Business Introduction"),
        ("services", "Featured Services"),
        ("products", "Featured Products"),
        ("why_choose_us", "Why Choose Us"),
        ("projects", "Completed Projects"),
        ("benefits", "Solar Benefits"),
        ("subsidy", "Government Subsidy Assistance"),
        ("testimonials", "Customer Testimonials"),
        ("faqs", "Frequently Asked Questions"),
        ("contact_cta", "Contact / Quote CTA"),
    ]

    section_key = models.CharField(max_length=50, unique=True, choices=SECTION_TYPES)
    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Title (Hindi)")
    subtitle = models.CharField(max_length=350, blank=True)
    subtitle_hi = models.CharField(max_length=350, blank=True, default="", verbose_name="Subtitle (Hindi)")
    content = models.TextField(blank=True)
    content_hi = models.TextField(blank=True, default="", verbose_name="Content (Hindi)")
    cta_text = models.CharField(max_length=80, blank=True)
    cta_text_hi = models.CharField(max_length=80, blank=True, default="", verbose_name="CTA Text (Hindi)")
    cta_url = models.CharField(max_length=255, blank=True)
    secondary_cta_text = models.CharField(max_length=80, blank=True)
    secondary_cta_text_hi = models.CharField(max_length=80, blank=True, default="", verbose_name="Secondary CTA Text (Hindi)")
    secondary_cta_url = models.CharField(max_length=255, blank=True)
    related_module_key = models.CharField(max_length=50, blank=True, help_text="Hide automatically when this module is disabled.")
    is_visible = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "Homepage Section"
        verbose_name_plural = "Homepage Sections"

    def __str__(self):
        return f"{self.display_order}. {self.title} ({self.section_key})"


class NavigationItem(models.Model):
    LOCATION_CHOICES = [
        ("header", "Header Menu"),
        ("footer", "Footer Quick Links"),
    ]

    label = models.CharField(max_length=80)
    label_hi = models.CharField(max_length=80, blank=True, default="", verbose_name="Label (Hindi)")
    url = models.CharField(max_length=255, help_text="Relative path (e.g., /services/) or full URL.")
    location = models.CharField(max_length=20, choices=LOCATION_CHOICES, default="header")
    module_key = models.CharField(max_length=50, blank=True, help_text="Optional module key; item hides automatically when module is disabled.")
    open_in_new_tab = models.BooleanField(default=False)
    is_visible = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["location", "display_order", "id"]
        verbose_name = "Navigation Item"
        verbose_name_plural = "Navigation Items"

    def __str__(self):
        return f"[{self.location}] {self.label} -> {self.url}"


class SubsidyContent(SingletonModel):
    class SchemeStatus(models.TextChoices):
        APPLICATIONS_OPEN = "applications_open", "Applications Open"
        TEMPORARILY_PAUSED = "temporarily_paused", "Temporarily Paused"
        LIMITED_SLOTS = "limited_slots", "Limited Slots"
        UPDATES_PENDING = "updates_pending", "Updates Pending"

    heading = models.CharField(max_length=200, default="PM Surya Ghar: Muft Bijli Yojana")
    heading_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Heading (Hindi)")
    scheme_name = models.CharField(max_length=160, default="PM Surya Ghar: Muft Bijli Yojana")
    scheme_name_hi = models.CharField(max_length=160, blank=True, default="", verbose_name="Scheme Name (Hindi)")
    scheme_status = models.CharField(
        max_length=32,
        choices=SchemeStatus.choices,
        default=SchemeStatus.UPDATES_PENDING,
        help_text="Never display outdated status as open. Admin must verify before publishing updates.",
    )
    subtitle = models.CharField(
        max_length=350,
        blank=True,
        default="Information on applicable government rooftop solar schemes, eligibility requirements, and official application portals.",
    )
    subtitle_hi = models.CharField(max_length=350, blank=True, default="", verbose_name="Subtitle (Hindi)")
    overview = models.TextField(
        blank=True,
        default="We provide assistance with documentation and guidance regarding applicable government solar subsidy schemes. Eligibility, applicable subsidy amounts, and disbursement timelines are strictly governed by official central and state government policies.",
    )
    overview_hi = models.TextField(blank=True, default="", verbose_name="Overview (Hindi)")
    scheme_details = models.TextField(
        blank=True,
        help_text="Enter ONLY verified scheme details from official government notifications.",
    )
    scheme_details_hi = models.TextField(
        blank=True,
        default="",
        verbose_name="Scheme Details (Hindi)",
        help_text="Enter ONLY verified Hindi scheme details from official government notifications.",
    )
    eligibility_criteria = models.TextField(
        blank=True,
        default="Applicable to eligible residential rooftop solar installations as per official PM Surya Ghar guidelines.\nCommercial and industrial connections are not eligible for PM Surya Ghar CFA.",
    )
    eligibility_criteria_hi = models.TextField(blank=True, default="", verbose_name="Eligibility Criteria (Hindi)")
    required_documents = models.TextField(blank=True)
    required_documents_hi = models.TextField(blank=True, default="", verbose_name="Required Documents (Hindi)")

    # Display toggles
    show_in_calculator = models.BooleanField(
        default=True,
        help_text="Display PM Surya Ghar optional subsidy estimate separately in the Solar Calculator.",
    )
    show_in_quotations = models.BooleanField(
        default=True,
        help_text="Allow authorized staff to include optional PM Surya Ghar subsidy info in quotations.",
    )

    # Configurable government subsidy slabs (₹)
    slab_1_kw_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=30000,
        help_text="Estimated CFA for first 1 kW (₹).",
    )
    slab_2_kw_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=60000,
        help_text="Total estimated CFA for first 2 kW (₹).",
    )
    slab_3_kw_max_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=78000,
        help_text="Maximum estimated CFA for 3 kW and above (₹).",
    )
    max_subsidy_cap = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=78000,
        help_text="Hard maximum cap for residential CFA (₹).",
    )
    eligible_categories = models.CharField(
        max_length=200,
        default="residential",
        help_text="Comma-separated eligible customer categories (e.g., residential). Commercial & industrial receive no PM Surya Ghar CFA.",
    )
    eligible_system_types = models.CharField(
        max_length=120,
        default="on_grid,hybrid",
        help_text="Comma-separated eligible system types (e.g., on_grid,hybrid).",
    )

    # Official source & verification
    official_portal_label = models.CharField(max_length=150, blank=True, default="PM Surya Ghar Official Portal")
    official_portal_label_hi = models.CharField(max_length=150, blank=True, default="", verbose_name="Official Portal Label (Hindi)")
    official_portal_url = models.URLField(blank=True, default="https://pmsuryaghar.gov.in")
    is_scheme_verified = models.BooleanField(
        default=False,
        help_text="Check ONLY after verifying current scheme status and slabs against official government notifications.",
    )
    last_verified_date = models.DateField(null=True, blank=True)
    verified_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="verified_subsidy_settings",
    )

    # Vendor registration verification (NEVER claim registered unless verified)
    vendor_registered_verified = models.BooleanField(
        default=False,
        help_text="Check ONLY after confirming active official PM Surya Ghar vendor registration.",
    )
    vendor_registration_number = models.CharField(max_length=120, blank=True)
    vendor_registration_name = models.CharField(max_length=200, blank=True)
    vendor_registration_name_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Vendor Registration Name (Hindi)")
    vendor_discom_circle = models.CharField(max_length=150, blank=True)
    vendor_discom_circle_hi = models.CharField(max_length=150, blank=True, default="", verbose_name="Vendor DISCOM Circle (Hindi)")
    vendor_verified_date = models.DateField(null=True, blank=True)

    disclaimer_text = models.TextField(
        default=(
            "This subsidy amount is an estimate only, NOT a guarantee. Actual PM Surya Ghar subsidy "
            "depends on customer eligibility, current scheme rules, official vendor requirements, DISCOM "
            "approvals, and government disbursement. Estimated subsidy is NOT deducted from the system cost, "
            "quotation amount, advance, balance, or customer payable amount."
        )
    )
    disclaimer_text_hi = models.TextField(blank=True, default="", verbose_name="Disclaimer Text (Hindi)")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Subsidy Content"
        verbose_name_plural = "Subsidy Content"

    def __str__(self):
        return self.scheme_name

    @property
    def eligible_categories_list(self) -> list[str]:
        return [c.strip().lower() for c in (self.eligible_categories or "").split(",") if c.strip()]

    @property
    def eligible_system_types_list(self) -> list[str]:
        return [s.strip().lower() for s in (self.eligible_system_types or "").split(",") if s.strip()]

    @property
    def verified_vendor_info(self) -> dict | None:
        if self.vendor_registered_verified and self.vendor_registration_number.strip():
            return {
                "registration_number": self.vendor_registration_number.strip(),
                "registration_name": self.vendor_registration_name.strip(),
                "registration_name_hi": self.vendor_registration_name_hi.strip(),
                "discom_circle": self.vendor_discom_circle.strip(),
                "discom_circle_hi": self.vendor_discom_circle_hi.strip(),
                "verified_date": self.vendor_verified_date,
            }
        return None

    def status_badge_class(self) -> str:
        if not self.is_scheme_verified:
            return "bg-secondary"
        return {
            self.SchemeStatus.APPLICATIONS_OPEN: "bg-success",
            self.SchemeStatus.LIMITED_SLOTS: "bg-warning text-dark",
            self.SchemeStatus.TEMPORARILY_PAUSED: "bg-danger",
            self.SchemeStatus.UPDATES_PENDING: "bg-secondary",
        }.get(self.scheme_status, "bg-secondary")

    def get_slab_summary(self) -> str:
        s1 = int(self.slab_1_kw_amount or 0)
        s2 = int(self.slab_2_kw_amount or 0)
        s3 = int(self.slab_3_kw_max_amount or 0)
        cap = int(self.max_subsidy_cap or s3)
        eff_max = min(s3, cap) if cap > 0 else s3
        return f"1 kW: ₹{s1:,} | 2 kW: ₹{s2:,} | 3 kW & above: max ₹{eff_max:,}"


class SubsidyAuditLog(models.Model):
    class Action(models.TextChoices):
        UPDATED = "updated", "Settings Updated"
        VERIFIED = "verified", "Scheme Verified"
        STATUS_CHANGED = "status_changed", "Scheme Status Changed"
        SLAB_UPDATED = "slab_updated", "Subsidy Slabs Updated"
        VENDOR_UPDATED = "vendor_updated", "Vendor Verification Updated"

    actor = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="subsidy_audit_logs",
    )
    action = models.CharField(max_length=32, choices=Action.choices, default=Action.UPDATED)
    summary = models.CharField(max_length=300)
    changes_json = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Subsidy Audit Log"
        verbose_name_plural = "Subsidy Audit Logs"

    def __str__(self):
        return f"[{self.created_at:%Y-%m-%d %H:%M}] {self.summary}"


class GovernmentResource(models.Model):
    class ResourceType(models.TextChoices):
        APPLY = "apply", "Apply for Subsidy"
        VENDORS = "vendors", "Check Registered Vendors"
        GUIDELINES = "guidelines", "Scheme Guidelines"
        ANNOUNCEMENTS = "announcements", "Latest Announcements"
        PORTAL = "portal", "Official Government Portal"
        OTHER = "other", "Other Official Resource"

    title = models.CharField(max_length=160)
    title_hi = models.CharField(max_length=160, blank=True, default="", verbose_name="Title (Hindi)")
    organization_name = models.CharField(max_length=180)
    organization_name_hi = models.CharField(max_length=180, blank=True, default="", verbose_name="Organization Name (Hindi)")
    url = models.URLField(max_length=500, help_text="Must be a verified official HTTPS URL.")
    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True, default="", verbose_name="Description (Hindi)")
    resource_type = models.CharField(
        max_length=24,
        choices=ResourceType.choices,
        default=ResourceType.PORTAL,
        db_index=True,
    )
    is_verified = models.BooleanField(
        default=False,
        help_text="Check ONLY after verifying the destination URL directly matches the stated official service.",
    )
    last_verified_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True, db_index=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "Government Resource"
        verbose_name_plural = "Government Resources"

    def __str__(self):
        return f"{self.title} ({self.organization_name})"


class WebsiteSEOSettings(SingletonModel):
    default_meta_title = models.CharField(max_length=160, blank=True, default="Solar Energy Solutions | Dholana, Madhya Pradesh")
    default_meta_title_hi = models.CharField(max_length=160, blank=True, default="", verbose_name="Default Meta Title (Hindi)")
    title_suffix = models.CharField(max_length=80, blank=True, default="")
    title_suffix_hi = models.CharField(max_length=80, blank=True, default="", verbose_name="Title Suffix (Hindi)")
    default_meta_description = models.TextField(
        blank=True,
        default="Solar dealership serving Dholana, Barnagar Road, Madhya Pradesh with residential, commercial, and industrial solar solutions.",
    )
    default_meta_description_hi = models.TextField(blank=True, default="", verbose_name="Default Meta Description (Hindi)")
    default_meta_keywords = models.CharField(max_length=300, blank=True)
    og_image = models.ImageField(upload_to="seo/", blank=True, null=True, validators=[validate_image_file])
    canonical_base_url = models.URLField(blank=True, help_text="Optional canonical domain URL once live.")
    google_analytics_id = models.CharField(max_length=60, blank=True)
    robots_txt_extra = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Website SEO Settings"
        verbose_name_plural = "Website SEO Settings"

    def __str__(self):
        return "Website SEO Settings"


class EmailSettings(SingletonModel):
    is_enabled = models.BooleanField(default=False, help_text="Enable only after filling valid SMTP server credentials.")
    smtp_host = models.CharField(max_length=200, blank=True)
    smtp_port = models.PositiveIntegerField(default=587)
    smtp_username = models.CharField(max_length=200, blank=True)
    smtp_password = models.CharField(max_length=255, blank=True)
    use_tls = models.BooleanField(default=True)
    use_ssl = models.BooleanField(default=False)
    from_email = models.EmailField(blank=True)
    admin_notification_email = models.EmailField(blank=True, help_text="Receives enquiry alerts when SMTP is enabled.")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Email Settings"
        verbose_name_plural = "Email Settings"

    def __str__(self):
        return f"SMTP Email Settings ({'Enabled' if self.is_enabled else 'Disabled'})"
