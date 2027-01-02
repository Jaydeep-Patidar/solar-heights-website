import base64
from decimal import Decimal
from django.conf import settings
from django.core import signing
from django.db import models, transaction
from django.utils import timezone

from apps.core.models import BusinessSettings, SingletonModel
from apps.core.validators import validate_image_file, validate_phone_number


class QuotationTemplate(SingletonModel):
    TAX_MODE_CHOICES = [
        ("exclusive", "Tax Exclusive (GST added on top)"),
        ("inclusive", "Tax Inclusive (GST included in unit price)"),
    ]

    prefix = models.CharField(max_length=20, default="SOL", help_text="e.g., SOL produces SOL-2026-0001")
    include_year = models.BooleanField(default=True)
    number_padding = models.PositiveSmallIntegerField(default=4)
    default_validity_days = models.PositiveSmallIntegerField(default=15)
    default_gst_rate = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("13.80"))
    default_tax_mode = models.CharField(max_length=16, choices=TAX_MODE_CHOICES, default="exclusive")
    signature_image = models.ImageField(upload_to="quotations/signatures/", blank=True, null=True, validators=[validate_image_file])
    authorized_signatory_name = models.CharField(max_length=120, blank=True)
    authorized_signatory_title = models.CharField(max_length=120, blank=True, default="Authorized Signatory")
    authorized_signatory_title_hi = models.CharField(max_length=120, blank=True, default="", verbose_name="Authorized Signatory Title (Hindi)")
    default_scope_of_work = models.TextField(
        blank=True,
        default="Supply, delivery, mounting structure installation, DC/AC cabling, inverter commissioning, and basic operational walkthrough.",
    )
    default_scope_of_work_hi = models.TextField(blank=True, default="", verbose_name="Default Scope of Work (Hindi)")
    default_payment_terms = models.TextField(
        blank=True,
        default="50% advance with order confirmation\n40% prior to material dispatch\n10% upon completion of installation & commissioning",
    )
    default_payment_terms_hi = models.TextField(blank=True, default="", verbose_name="Default Payment Terms (Hindi)")
    default_installation_timeline = models.CharField(
        max_length=200,
        blank=True,
        default="7 to 15 working days from site readiness & advance receipt (subject to weather/DISCOM approvals).",
    )
    default_installation_timeline_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Default Installation Timeline (Hindi)")
    default_warranty_terms = models.TextField(
        blank=True,
        default="Equipment warranty is provided strictly as per the respective manufacturer's official warranty terms.",
    )
    default_warranty_terms_hi = models.TextField(blank=True, default="", verbose_name="Default Warranty Terms (Hindi)")
    default_terms_and_conditions = models.TextField(
        blank=True,
        default=(
            "1. This quotation is valid until the specified validity date.\n"
            "2. Prices may change if government tax rates or material costs vary significantly after expiry.\n"
            "3. Structural modifications, civil work, or DISCOM statutory fees are excluded unless explicitly listed.\n"
            "4. Government subsidy, if applicable, is subject to official government rules and approvals."
        ),
    )
    default_terms_and_conditions_hi = models.TextField(blank=True, default="", verbose_name="Default Terms & Conditions (Hindi)")
    footer_text = models.CharField(
        max_length=300,
        blank=True,
        default="Thank you for considering our solar energy solutions.",
    )
    footer_text_hi = models.CharField(max_length=300, blank=True, default="", verbose_name="Footer Text (Hindi)")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Quotation Template Settings"
        verbose_name_plural = "Quotation Template Settings"

    def __str__(self):
        return f"Quotation Template ({self.prefix})"


class QuotationSequence(models.Model):
    prefix = models.CharField(max_length=20)
    year = models.PositiveIntegerField(default=0)
    last_number = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ("prefix", "year")
        verbose_name = "Quotation Sequence"
        verbose_name_plural = "Quotation Sequences"

    @classmethod
    def next_number(cls, template_cfg: QuotationTemplate | None = None) -> str:
        cfg = template_cfg or QuotationTemplate.get_solo()
        prefix = (cfg.prefix or "SOL").strip().upper()
        year = timezone.localdate().year if cfg.include_year else 0
        padding = max(3, int(cfg.number_padding or 4))

        with transaction.atomic():
            seq, _ = cls.objects.select_for_update().get_or_create(
                prefix=prefix,
                year=year,
                defaults={"last_number": 0},
            )
            seq.last_number += 1
            seq.save(update_fields=["last_number"])
            number_str = str(seq.last_number).zfill(padding)

        if year:
            return f"{prefix}-{year}-{number_str}"
        return f"{prefix}-{number_str}"


class Quotation(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        SENT = "sent", "Sent"
        VIEWED = "viewed", "Viewed"
        ACCEPTED = "accepted", "Accepted"
        REJECTED = "rejected", "Rejected"
        EXPIRED = "expired", "Expired"

    class SystemType(models.TextChoices):
        ON_GRID = "on_grid", "On-Grid"
        OFF_GRID = "off_grid", "Off-Grid"
        HYBRID = "hybrid", "Hybrid"
        OTHER = "other", "Other"

    class CustomerCategory(models.TextChoices):
        RESIDENTIAL = "residential", "Residential"
        COMMERCIAL = "commercial", "Commercial"
        INDUSTRIAL = "industrial", "Industrial"
        AGRICULTURAL = "agricultural", "Agricultural"
        OTHER = "other", "Other"

    class Language(models.TextChoices):
        EN = "en", "English"
        HI = "hi", "Hindi (हिंदी)"

    quotation_number = models.CharField(max_length=40, unique=True, db_index=True)
    language = models.CharField(
        max_length=5,
        choices=Language.choices,
        default=Language.EN,
        db_index=True,
        help_text="Preferred language for the quotation PDF and customer communication.",
    )
    revision_number = models.PositiveIntegerField(default=1)
    lead = models.ForeignKey(
        "leads.Lead",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="quotations",
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT, db_index=True)
    tax_mode = models.CharField(
        max_length=16,
        choices=QuotationTemplate.TAX_MODE_CHOICES,
        default="exclusive",
    )

    # Customer details (snapshot on quotation itself)
    customer_name = models.CharField(max_length=150, db_index=True)
    phone = models.CharField(max_length=25, validators=[validate_phone_number], db_index=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=120, blank=True)
    customer_category = models.CharField(max_length=24, choices=CustomerCategory.choices, default=CustomerCategory.RESIDENTIAL)
    monthly_electricity_bill = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    monthly_consumption_kwh = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    quotation_date = models.DateField(default=timezone.localdate, db_index=True)
    validity_date = models.DateField()
    customer_notes = models.TextField(blank=True)

    # Technical details
    system_capacity_kw = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    panel_wattage = models.PositiveIntegerField(null=True, blank=True)
    number_of_panels = models.PositiveIntegerField(null=True, blank=True)
    inverter_capacity = models.CharField(max_length=100, blank=True)
    system_type = models.CharField(max_length=20, choices=SystemType.choices, default=SystemType.ON_GRID)
    estimated_monthly_generation = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    warranty_details = models.TextField(blank=True)
    installation_scope = models.TextField(blank=True)
    technical_notes = models.TextField(blank=True)

    # Financial summary (server-side calculated, Decimal only)
    subtotal = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    item_discount_total = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    additional_discount = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    taxable_amount = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    gst_total = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    additional_charges = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    transportation_charges = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    grand_total = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    advance_payment = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    remaining_balance = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))

    # Optional separate PM Surya Ghar subsidy estimate (NEVER deducted from grand_total, advance, balance, or payments)
    include_pm_surya_ghar = models.BooleanField(
        default=False,
        help_text="Include optional PM Surya Ghar subsidy informational section (never deducted from payable amount).",
    )
    subsidy_estimate_amount = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    subsidy_estimate_note = models.TextField(blank=True)

    # Immutable historical PM Surya Ghar subsidy snapshot
    snapshot_subsidy_scheme_name = models.CharField(max_length=160, blank=True)
    snapshot_subsidy_scheme_status = models.CharField(max_length=60, blank=True)
    snapshot_subsidy_rate_summary = models.CharField(max_length=255, blank=True)
    snapshot_subsidy_eligible = models.BooleanField(default=False)
    snapshot_subsidy_eligibility_note = models.TextField(blank=True)
    snapshot_subsidy_verified = models.BooleanField(default=False)
    snapshot_subsidy_verified_date = models.DateField(null=True, blank=True)
    snapshot_subsidy_source_url = models.URLField(blank=True)
    snapshot_vendor_registered_verified = models.BooleanField(default=False)
    snapshot_vendor_registration_number = models.CharField(max_length=120, blank=True)

    # Historical business & terms snapshot (protects old quotations from branding/price edits)
    snapshot_business_name = models.CharField(max_length=200, blank=True)
    snapshot_address = models.TextField(blank=True)
    snapshot_phone = models.CharField(max_length=40, blank=True)
    snapshot_email = models.CharField(max_length=200, blank=True)
    snapshot_website = models.CharField(max_length=255, blank=True)
    snapshot_gstin = models.CharField(max_length=30, blank=True)
    snapshot_logo_name = models.CharField(max_length=500, blank=True)
    snapshot_signature_name = models.CharField(max_length=500, blank=True)
    snapshot_signatory_name = models.CharField(max_length=120, blank=True)
    snapshot_signatory_title = models.CharField(max_length=120, blank=True)
    snapshot_payment_terms = models.TextField(blank=True)
    snapshot_installation_timeline = models.CharField(max_length=255, blank=True)
    snapshot_warranty_terms = models.TextField(blank=True)
    snapshot_terms_and_conditions = models.TextField(blank=True)
    snapshot_footer_text = models.CharField(max_length=300, blank=True)

    # Tracking
    sent_at = models.DateTimeField(null=True, blank=True)
    viewed_at = models.DateTimeField(null=True, blank=True)
    accepted_at = models.DateTimeField(null=True, blank=True)
    rejected_at = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_quotations",
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="updated_quotations",
    )
    is_deleted = models.BooleanField(default=False, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Quotation"
        verbose_name_plural = "Quotations"
        indexes = [
            models.Index(fields=["status", "-created_at"]),
            models.Index(fields=["is_deleted", "-quotation_date"]),
        ]

    def __str__(self):
        return f"{self.quotation_number} - {self.customer_name}"

    def apply_business_snapshot(self, business: BusinessSettings | None = None, template_cfg: QuotationTemplate | None = None):
        biz = business or BusinessSettings.get_solo()
        tpl = template_cfg or QuotationTemplate.get_solo()
        use_hi = (self.language or "en").lower().startswith("hi")
        self.snapshot_business_name = biz.business_name
        self.snapshot_address = (biz.address_hi.strip() if use_hi and biz.address_hi.strip() else biz.address)
        self.snapshot_phone = biz.phone_number
        self.snapshot_email = biz.email
        self.snapshot_website = biz.website_url
        self.snapshot_gstin = biz.verified_gstin
        self.snapshot_logo_name = biz.logo.name if biz.logo else ""
        self.snapshot_signature_name = tpl.signature_image.name if tpl.signature_image else ""
        self.snapshot_signatory_name = tpl.authorized_signatory_name
        self.snapshot_signatory_title = (
            tpl.authorized_signatory_title_hi.strip()
            if use_hi and tpl.authorized_signatory_title_hi.strip()
            else tpl.authorized_signatory_title
        )
        if not self.installation_scope:
            self.installation_scope = (
                tpl.default_scope_of_work_hi.strip()
                if use_hi and tpl.default_scope_of_work_hi.strip()
                else tpl.default_scope_of_work
            )
        if not self.warranty_details:
            self.warranty_details = (
                tpl.default_warranty_terms_hi.strip()
                if use_hi and tpl.default_warranty_terms_hi.strip()
                else tpl.default_warranty_terms
            )
        self.snapshot_payment_terms = (
            tpl.default_payment_terms_hi.strip()
            if use_hi and tpl.default_payment_terms_hi.strip()
            else tpl.default_payment_terms
        )
        self.snapshot_installation_timeline = (
            tpl.default_installation_timeline_hi.strip()
            if use_hi and tpl.default_installation_timeline_hi.strip()
            else tpl.default_installation_timeline
        )
        self.snapshot_warranty_terms = (
            tpl.default_warranty_terms_hi.strip()
            if use_hi and tpl.default_warranty_terms_hi.strip()
            else tpl.default_warranty_terms
        )
        self.snapshot_terms_and_conditions = (
            tpl.default_terms_and_conditions_hi.strip()
            if use_hi and tpl.default_terms_and_conditions_hi.strip()
            else tpl.default_terms_and_conditions
        )
        self.snapshot_footer_text = (
            tpl.footer_text_hi.strip()
            if use_hi and tpl.footer_text_hi.strip()
            else tpl.footer_text
        )

    def apply_subsidy_snapshot(self, subsidy_cfg=None):
        """
        Compute & store an immutable historical snapshot of PM Surya Ghar subsidy details.
        Does NOT modify subtotal, tax, grand_total, advance_payment, or remaining_balance.
        """
        if not self.include_pm_surya_ghar:
            self.subsidy_estimate_amount = None
            self.snapshot_subsidy_scheme_name = ""
            self.snapshot_subsidy_scheme_status = ""
            self.snapshot_subsidy_rate_summary = ""
            self.snapshot_subsidy_eligible = False
            self.snapshot_subsidy_eligibility_note = ""
            self.snapshot_subsidy_verified = False
            self.snapshot_subsidy_verified_date = None
            self.snapshot_subsidy_source_url = ""
            self.snapshot_vendor_registered_verified = False
            self.snapshot_vendor_registration_number = ""
            return

        from apps.core.subsidy import calculate_pm_surya_ghar_subsidy

        info = calculate_pm_surya_ghar_subsidy(
            capacity_kw=self.system_capacity_kw or Decimal("0"),
            customer_category=self.customer_category,
            system_type=self.system_type,
            subsidy_cfg=subsidy_cfg,
        )
        self.subsidy_estimate_amount = info["estimated_amount"] if info["is_eligible"] else Decimal("0.00")
        self.snapshot_subsidy_scheme_name = info["scheme_name"]
        self.snapshot_subsidy_scheme_status = info["scheme_status_display"]
        self.snapshot_subsidy_rate_summary = info["rate_summary"]
        self.snapshot_subsidy_eligible = info["is_eligible"]
        self.snapshot_subsidy_eligibility_note = info["eligibility_reason"]
        self.snapshot_subsidy_verified = info["is_scheme_verified"]
        self.snapshot_subsidy_verified_date = info["last_verified_date"]
        self.snapshot_subsidy_source_url = info["official_portal_url"]
        self.snapshot_vendor_registered_verified = info["vendor_registered_verified"]
        self.snapshot_vendor_registration_number = info["vendor_registration_number"]
        if not self.subsidy_estimate_note:
            self.subsidy_estimate_note = info["disclaimer"]

    def get_share_token(self) -> str:
        """Return a WhatsApp/URL-safe signed token (no colons or special chars)."""
        signer = signing.TimestampSigner(salt="quotation-pdf-share")
        signed = signer.sign(f"{self.pk}:{self.revision_number}")
        return base64.urlsafe_b64encode(signed.encode("utf-8")).decode("ascii").rstrip("=")

    @staticmethod
    def verify_share_token(token: str):
        signer = signing.TimestampSigner(salt="quotation-pdf-share")
        max_age = getattr(settings, "QUOTATION_SHARE_TOKEN_MAX_AGE", 14 * 24 * 3600)
        raw_signed = token
        # Support new URL-safe base64 tokens AND legacy colon-separated tokens
        if ":" not in token:
            try:
                padded = token + "=" * (-len(token) % 4)
                raw_signed = base64.urlsafe_b64decode(padded.encode("ascii")).decode("utf-8")
            except Exception as exc:
                raise signing.BadSignature("Malformed quotation share token.") from exc
        value = signer.unsign(raw_signed, max_age=max_age)
        pk_str = value.split(":", 1)[0]
        return int(pk_str)

    def status_badge_class(self):
        return {
            "draft": "bg-secondary",
            "sent": "bg-primary",
            "viewed": "bg-info text-dark",
            "accepted": "bg-success",
            "rejected": "bg-danger",
            "expired": "bg-warning text-dark",
        }.get(self.status, "bg-secondary")

    @property
    def is_expired_by_date(self) -> bool:
        return self.validity_date < timezone.localdate() and self.status in {self.Status.DRAFT, self.Status.SENT, self.Status.VIEWED}


class QuotationItem(models.Model):
    DISCOUNT_TYPE_CHOICES = [
        ("flat", "Flat (₹)"),
        ("percent", "Percent (%)"),
    ]

    quotation = models.ForeignKey(Quotation, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey("cms.Product", on_delete=models.SET_NULL, null=True, blank=True, related_name="quotation_items")
    service = models.ForeignKey("cms.Service", on_delete=models.SET_NULL, null=True, blank=True, related_name="quotation_items")
    item_name = models.CharField(max_length=200)
    category = models.CharField(max_length=100, blank=True)
    brand = models.CharField(max_length=100, blank=True)
    model_number = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("1.00"))
    unit = models.CharField(max_length=40, default="Nos")
    unit_price = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    discount_type = models.CharField(max_length=10, choices=DISCOUNT_TYPE_CHOICES, default="flat")
    discount_value = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    discount_amount = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    gst_rate = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("0.00"))
    taxable_amount = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    gst_amount = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    line_total = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "Quotation Item"
        verbose_name_plural = "Quotation Items"

    def __str__(self):
        return f"{self.item_name} ({self.quantity} {self.unit})"


class QuotationTax(models.Model):
    quotation = models.ForeignKey(Quotation, on_delete=models.CASCADE, related_name="tax_breakdowns")
    tax_name = models.CharField(max_length=60)
    rate = models.DecimalField(max_digits=5, decimal_places=2)
    taxable_amount = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    tax_amount = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))

    class Meta:
        ordering = ["rate"]
        verbose_name = "Quotation Tax Summary"
        verbose_name_plural = "Quotation Tax Summaries"

    def __str__(self):
        return f"{self.tax_name} ({self.rate}%) - {self.tax_amount}"


class QuotationPayment(models.Model):
    METHOD_CHOICES = [
        ("cash", "Cash"),
        ("upi", "UPI"),
        ("bank_transfer", "Bank Transfer / NEFT / RTGS"),
        ("cheque", "Cheque"),
        ("card", "Card"),
        ("other", "Other"),
    ]

    quotation = models.ForeignKey(Quotation, on_delete=models.CASCADE, related_name="payments")
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    payment_date = models.DateField(default=timezone.localdate)
    method = models.CharField(max_length=24, choices=METHOD_CHOICES, default="bank_transfer")
    reference = models.CharField(max_length=120, blank=True)
    notes = models.CharField(max_length=255, blank=True)
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-payment_date", "-created_at"]
        verbose_name = "Quotation Payment"
        verbose_name_plural = "Quotation Payments"

    def __str__(self):
        return f"{self.quotation.quotation_number} - ₹{self.amount}"


class QuotationActivityLog(models.Model):
    quotation = models.ForeignKey(Quotation, on_delete=models.CASCADE, related_name="activity_logs")
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=80)
    description = models.TextField()
    revision_number = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Quotation Activity Log"
        verbose_name_plural = "Quotation Activity Logs"

    def __str__(self):
        return f"{self.quotation.quotation_number} - {self.action}"


class SalesOrder(models.Model):
    class Status(models.TextChoices):
        CONFIRMED = "confirmed", "Confirmed"
        IN_PROGRESS = "in_progress", "In Progress"
        DISPATCHED = "dispatched", "Dispatched"
        INSTALLATION = "installation", "Under Installation"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    order_number = models.CharField(max_length=40, unique=True, db_index=True)
    quotation = models.OneToOneField(
        Quotation,
        on_delete=models.PROTECT,
        related_name="sales_order",
    )
    customer_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=25)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    system_capacity_kw = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    total_amount = models.DecimalField(max_digits=14, decimal_places=2)
    advance_amount = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    balance_amount = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.CONFIRMED, db_index=True)
    notes = models.TextField(blank=True)
    converted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    order_date = models.DateField(default=timezone.localdate)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Sales Order"
        verbose_name_plural = "Sales Orders"

    def __str__(self):
        return f"{self.order_number} ({self.customer_name})"

    def status_badge_class(self):
        return {
            "confirmed": "bg-primary",
            "in_progress": "bg-info text-dark",
            "dispatched": "bg-warning text-dark",
            "installation": "bg-secondary",
            "completed": "bg-success",
            "cancelled": "bg-danger",
        }.get(self.status, "bg-secondary")
