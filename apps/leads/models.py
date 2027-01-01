from django.conf import settings
from django.db import models, transaction
from django.utils import timezone

from apps.core.validators import validate_phone_number


class LeadSequence(models.Model):
    prefix = models.CharField(max_length=16, default="SH")
    year = models.PositiveIntegerField(default=0)
    last_number = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ("prefix", "year")
        verbose_name = "Lead Sequence"
        verbose_name_plural = "Lead Sequences"

    @classmethod
    def next_code(cls, prefix: str = "SH", padding: int = 5) -> str:
        prefix = (prefix or "SH").strip().upper()
        year = timezone.localdate().year
        with transaction.atomic():
            seq, _ = cls.objects.select_for_update().get_or_create(
                prefix=prefix,
                year=year,
                defaults={"last_number": 0},
            )
            seq.last_number += 1
            seq.save(update_fields=["last_number"])
            number_str = str(seq.last_number).zfill(padding)
        return f"{prefix}-{year}-{number_str}"


class ContactEnquiry(models.Model):
    LANGUAGE_CHOICES = [
        ("en", "English"),
        ("hi", "Hindi (हिंदी)"),
    ]

    customer_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=25, validators=[validate_phone_number])
    email = models.EmailField(blank=True)
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    language = models.CharField(max_length=5, choices=LANGUAGE_CHOICES, default="en", db_index=True)
    source_page = models.CharField(max_length=120, blank=True, default="contact")
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Enquiry"
        verbose_name_plural = "Contact Enquiries"

    def __str__(self):
        return f"{self.customer_name} - {self.phone}"


class Lead(models.Model):
    class CustomerCategory(models.TextChoices):
        RESIDENTIAL = "residential", "Residential"
        COMMERCIAL = "commercial", "Commercial"
        INDUSTRIAL = "industrial", "Industrial"
        AGRICULTURAL = "agricultural", "Agricultural"
        OTHER = "other", "Other"

    class Status(models.TextChoices):
        NEW = "new", "New"
        CONTACTED = "contacted", "Contacted"
        QUALIFIED = "qualified", "Qualified"
        QUOTATION_SENT = "quotation_sent", "Quotation Sent"
        NEGOTIATION = "negotiation", "Negotiation"
        CONVERTED = "converted", "Converted"
        LOST = "lost", "Lost"

    class Source(models.TextChoices):
        WEBSITE_QUOTE = "website_quote", "Website Quote Form"
        WEBSITE_CONTACT = "website_contact", "Website Contact Form"
        SOLAR_CALCULATOR = "solar_calculator", "Solar Calculator"
        WEBSITE_WHATSAPP = "website_whatsapp", "Website WhatsApp"
        WHATSAPP = "whatsapp", "WhatsApp"
        PHONE = "phone", "Phone Call"
        WALK_IN = "walk_in", "Walk-In"
        REFERRAL = "referral", "Referral"
        OTHER = "other", "Other"

    class Language(models.TextChoices):
        EN = "en", "English"
        HI = "hi", "Hindi (हिंदी)"

    lead_code = models.CharField(max_length=32, unique=True, null=True, blank=True, db_index=True)
    language = models.CharField(max_length=5, choices=Language.choices, default=Language.EN, db_index=True)
    customer_name = models.CharField(max_length=150, db_index=True)
    phone = models.CharField(max_length=25, validators=[validate_phone_number], db_index=True)
    email = models.EmailField(blank=True, db_index=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=120, blank=True)
    customer_category = models.CharField(
        max_length=24,
        choices=CustomerCategory.choices,
        default=CustomerCategory.RESIDENTIAL,
        db_index=True,
    )
    enquiry_type = models.CharField(max_length=80, blank=True)
    monthly_electricity_bill = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    monthly_consumption_kwh = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    required_capacity_kw = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    interested_service = models.ForeignKey(
        "cms.Service",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="leads",
    )
    interested_product = models.ForeignKey(
        "cms.Product",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="leads",
    )
    message = models.TextField(blank=True)
    source_page_url = models.CharField(max_length=500, blank=True)
    enquiry_source = models.CharField(max_length=32, choices=Source.choices, default=Source.WEBSITE_QUOTE, db_index=True)
    whatsapp_submission_token = models.CharField(max_length=64, unique=True, null=True, blank=True, db_index=True)
    whatsapp_clicked_at = models.DateTimeField(null=True, blank=True)
    whatsapp_external_id = models.CharField(
        max_length=120,
        blank=True,
        help_text="Reserved for official WhatsApp Business Platform webhook message/conversation ID.",
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_leads",
    )
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.NEW, db_index=True)
    next_follow_up_date = models.DateField(null=True, blank=True, db_index=True)
    is_possible_duplicate = models.BooleanField(default=False)
    is_deleted = models.BooleanField(default=False, db_index=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Lead"
        verbose_name_plural = "Leads"
        indexes = [
            models.Index(fields=["status", "-created_at"]),
            models.Index(fields=["assigned_to", "status"]),
            models.Index(fields=["is_deleted", "-created_at"]),
        ]

    def save(self, *args, **kwargs):
        if not self.lead_code:
            self.lead_code = LeadSequence.next_code(prefix="SH", padding=5)
        super().save(*args, **kwargs)

    def __str__(self):
        prefix = f"[{self.lead_code}] " if self.lead_code else ""
        return f"{prefix}{self.customer_name} ({self.phone}) - {self.get_status_display()}"

    def soft_delete(self):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=["is_deleted", "deleted_at", "updated_at"])

    def status_badge_class(self):
        return {
            "new": "bg-primary",
            "contacted": "bg-info text-dark",
            "qualified": "bg-warning text-dark",
            "quotation_sent": "bg-secondary",
            "negotiation": "bg-dark",
            "converted": "bg-success",
            "lost": "bg-danger",
        }.get(self.status, "bg-secondary")


class LeadNote(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="notes")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="lead_notes",
    )
    note = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Lead Note"
        verbose_name_plural = "Lead Notes"

    def __str__(self):
        return f"Note on {self.lead.customer_name}"


class LeadActivity(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="activities")
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="lead_activities",
    )
    action = models.CharField(max_length=80)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Lead Activity"
        verbose_name_plural = "Lead Activities"

    def __str__(self):
        return f"{self.action} - {self.lead.customer_name}"


class FollowUp(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="follow_ups")
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="follow_ups",
    )
    due_date = models.DateField(db_index=True)
    due_time = models.TimeField(null=True, blank=True)
    remarks = models.CharField(max_length=300)
    is_completed = models.BooleanField(default=False, db_index=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["is_completed", "due_date", "due_time"]
        verbose_name = "Follow-Up"
        verbose_name_plural = "Follow-Ups"

    def __str__(self):
        return f"Follow-up {self.lead.customer_name} on {self.due_date}"

    @property
    def is_overdue(self):
        return not self.is_completed and self.due_date < timezone.localdate()
