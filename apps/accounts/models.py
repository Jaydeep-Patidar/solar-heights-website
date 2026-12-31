from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.core.validators import validate_image_file


class User(AbstractUser):
    class Role(models.TextChoices):
        SUPER_ADMIN = "super_admin", "Super Admin"
        ADMIN = "admin", "Admin"
        CONTENT_MANAGER = "content_manager", "Content Manager"
        SALES_STAFF = "sales_staff", "Sales Staff"

    role = models.CharField(
        max_length=32,
        choices=Role.choices,
        default=Role.SALES_STAFF,
        db_index=True,
    )
    phone = models.CharField(max_length=20, blank=True)
    designation = models.CharField(max_length=100, blank=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True, validators=[validate_image_file])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["username"]
        verbose_name = "User"
        verbose_name_plural = "Users"

    def __str__(self):
        full_name = self.get_full_name().strip()
        return f"{full_name} ({self.get_role_display()})" if full_name else f"{self.username} ({self.get_role_display()})"

    @property
    def is_super_admin(self) -> bool:
        return self.is_superuser or self.role == self.Role.SUPER_ADMIN

    @property
    def is_admin_level(self) -> bool:
        return self.is_super_admin or self.role == self.Role.ADMIN

    @property
    def can_manage_content(self) -> bool:
        return self.is_admin_level or self.role == self.Role.CONTENT_MANAGER

    @property
    def can_manage_leads(self) -> bool:
        return self.is_admin_level or self.role == self.Role.SALES_STAFF

    @property
    def can_manage_quotations(self) -> bool:
        return self.is_admin_level or self.role == self.Role.SALES_STAFF

    @property
    def can_manage_orders(self) -> bool:
        return self.is_admin_level

    @property
    def can_manage_users(self) -> bool:
        return self.is_super_admin

    @property
    def can_manage_settings(self) -> bool:
        return self.is_super_admin

    @property
    def display_name(self) -> str:
        return self.get_full_name().strip() or self.username


class ActivityLog(models.Model):
    class Action(models.TextChoices):
        CREATE = "create", "Created"
        UPDATE = "update", "Updated"
        DELETE = "delete", "Deleted"
        STATUS = "status", "Status Changed"
        LOGIN = "login", "Logged In"
        LOGOUT = "logout", "Logged Out"
        EXPORT = "export", "Exported"
        PDF = "pdf", "Generated PDF"
        EMAIL = "email", "Sent Email"
        WHATSAPP = "whatsapp", "Shared WhatsApp"
        CONVERT = "convert", "Converted to Order"
        OTHER = "other", "Other"

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="activity_logs",
    )
    action = models.CharField(max_length=24, choices=Action.choices, default=Action.OTHER, db_index=True)
    module = models.CharField(max_length=60, db_index=True)
    object_type = models.CharField(max_length=80, blank=True)
    object_id = models.CharField(max_length=64, blank=True)
    description = models.TextField()
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Activity Log"
        verbose_name_plural = "Activity Logs"
        indexes = [
            models.Index(fields=["module", "-created_at"]),
            models.Index(fields=["action", "-created_at"]),
        ]

    def __str__(self):
        actor = self.user.username if self.user else "System"
        return f"[{self.created_at:%Y-%m-%d %H:%M}] {actor} - {self.module}: {self.description[:60]}"
