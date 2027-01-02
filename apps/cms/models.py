from django.db import models
from django.utils.text import slugify

from apps.core.validators import validate_image_file


def unique_slugify(model_class, value, instance_pk=None):
    base = slugify(value) or "item"
    slug = base
    counter = 1
    qs = model_class.objects.all()
    if instance_pk:
        qs = qs.exclude(pk=instance_pk)
    while qs.filter(slug=slug).exists():
        counter += 1
        slug = f"{base}-{counter}"
    return slug


class ServiceCategory(models.Model):
    name = models.CharField(max_length=120, unique=True)
    name_hi = models.CharField(max_length=120, blank=True, default="", verbose_name="Name (Hindi)")
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True, default="", verbose_name="Description (Hindi)")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Service Category"
        verbose_name_plural = "Service Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slugify(ServiceCategory, self.name, self.pk)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Service(models.Model):
    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="services",
    )
    title = models.CharField(max_length=180)
    title_hi = models.CharField(max_length=180, blank=True, default="", verbose_name="Title (Hindi)")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    icon_class = models.CharField(max_length=60, default="bi-sun", help_text="Bootstrap Icons class, e.g., bi-sun")
    short_description = models.CharField(max_length=320, blank=True)
    short_description_hi = models.CharField(max_length=320, blank=True, default="", verbose_name="Short Description (Hindi)")
    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True, default="", verbose_name="Description (Hindi)")
    key_features = models.TextField(blank=True, help_text="One feature per line.")
    key_features_hi = models.TextField(blank=True, default="", verbose_name="Key Features (Hindi)")
    image = models.ImageField(upload_to="services/", blank=True, null=True, validators=[validate_image_file])
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True, db_index=True)
    display_order = models.PositiveIntegerField(default=0)
    meta_title = models.CharField(max_length=160, blank=True)
    meta_title_hi = models.CharField(max_length=160, blank=True, default="", verbose_name="Meta Title (Hindi)")
    meta_description = models.CharField(max_length=300, blank=True)
    meta_description_hi = models.CharField(max_length=300, blank=True, default="", verbose_name="Meta Description (Hindi)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "title"]
        verbose_name = "Service"
        verbose_name_plural = "Services"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slugify(Service, self.title, self.pk)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ProductCategory(models.Model):
    name = models.CharField(max_length=120, unique=True)
    name_hi = models.CharField(max_length=120, blank=True, default="", verbose_name="Name (Hindi)")
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True, default="", verbose_name="Description (Hindi)")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Product Category"
        verbose_name_plural = "Product Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slugify(ProductCategory, self.name, self.pk)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Product(models.Model):
    AVAILABILITY_CHOICES = [
        ("in_stock", "In Stock"),
        ("available_on_order", "Available on Order"),
        ("out_of_stock", "Out of Stock"),
        ("contact_for_availability", "Contact for Availability"),
    ]

    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
    )
    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Name (Hindi)")
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    brand = models.CharField(max_length=120, blank=True)
    model_number = models.CharField(max_length=120, blank=True)
    short_description = models.CharField(max_length=320, blank=True)
    short_description_hi = models.CharField(max_length=320, blank=True, default="", verbose_name="Short Description (Hindi)")
    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True, default="", verbose_name="Description (Hindi)")
    technical_specifications = models.TextField(
        blank=True,
        help_text="Enter specifications as 'Key: Value' per line.",
    )
    warranty_details = models.CharField(max_length=255, blank=True)
    warranty_details_hi = models.CharField(max_length=255, blank=True, default="", verbose_name="Warranty Details (Hindi)")
    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Optional indicative price. Leave blank to show 'Request Price'.",
    )
    unit = models.CharField(max_length=40, default="Nos", blank=True)
    default_gst_rate = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="Optional default GST % for quotations.")
    availability = models.CharField(max_length=32, choices=AVAILABILITY_CHOICES, default="contact_for_availability")
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True, db_index=True)
    display_order = models.PositiveIntegerField(default=0)
    meta_title = models.CharField(max_length=160, blank=True)
    meta_title_hi = models.CharField(max_length=160, blank=True, default="", verbose_name="Meta Title (Hindi)")
    meta_description = models.CharField(max_length=300, blank=True)
    meta_description_hi = models.CharField(max_length=300, blank=True, default="", verbose_name="Meta Description (Hindi)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Product"
        verbose_name_plural = "Products"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slugify(Product, f"{self.brand} {self.name}".strip(), self.pk)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.brand})" if self.brand else self.name

    @property
    def primary_image(self):
        return self.images.filter(is_primary=True).first() or self.images.first()

    @property
    def specs_list(self):
        rows = []
        for line in (self.technical_specifications or "").splitlines():
            line = line.strip()
            if not line:
                continue
            if ":" in line:
                k, v = line.split(":", 1)
                rows.append((k.strip(), v.strip()))
            else:
                rows.append((line, ""))
        return rows


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="products/", validators=[validate_image_file])
    alt_text = models.CharField(max_length=200, blank=True)
    alt_text_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Alt Text (Hindi)")
    is_primary = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_primary", "display_order", "id"]
        verbose_name = "Product Image"
        verbose_name_plural = "Product Images"

    def __str__(self):
        return f"Image for {self.product.name}"


class Project(models.Model):
    CATEGORY_CHOICES = [
        ("residential", "Residential"),
        ("commercial", "Commercial"),
        ("industrial", "Industrial"),
        ("agricultural", "Agricultural"),
        ("other", "Other"),
    ]
    INSTALLATION_CHOICES = [
        ("on_grid", "On-Grid"),
        ("off_grid", "Off-Grid"),
        ("hybrid", "Hybrid"),
        ("rooftop", "Rooftop"),
        ("ground_mounted", "Ground Mounted"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Title (Hindi)")
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    location = models.CharField(max_length=200, blank=True)
    location_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Location (Hindi)")
    system_capacity_kw = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    project_category = models.CharField(max_length=32, choices=CATEGORY_CHOICES, default="residential", db_index=True)
    installation_type = models.CharField(max_length=32, choices=INSTALLATION_CHOICES, default="on_grid")
    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True, default="", verbose_name="Description (Hindi)")
    completion_date = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True, db_index=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_featured", "display_order", "-completion_date", "-created_at"]
        verbose_name = "Project"
        verbose_name_plural = "Projects"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slugify(Project, self.title, self.pk)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    @property
    def primary_image(self):
        return self.images.filter(is_primary=True).first() or self.images.first()


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="projects/", validators=[validate_image_file])
    caption = models.CharField(max_length=200, blank=True)
    caption_hi = models.CharField(max_length=200, blank=True, default="", verbose_name="Caption (Hindi)")
    is_primary = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_primary", "display_order", "id"]
        verbose_name = "Project Image"
        verbose_name_plural = "Project Images"

    def __str__(self):
        return f"Image for {self.project.title}"


class Testimonial(models.Model):
    customer_name = models.CharField(max_length=150)
    location = models.CharField(max_length=150, blank=True)
    location_hi = models.CharField(max_length=150, blank=True, default="", verbose_name="Location (Hindi)")
    customer_type = models.CharField(max_length=60, blank=True, help_text="e.g., Residential, Commercial, Industrial")
    customer_type_hi = models.CharField(max_length=60, blank=True, default="", verbose_name="Customer Type (Hindi)")
    rating = models.PositiveSmallIntegerField(default=5, choices=[(i, f"{i} Stars") for i in range(1, 6)])
    message = models.TextField()
    message_hi = models.TextField(blank=True, default="", verbose_name="Message (Hindi)")
    is_approved = models.BooleanField(default=False, db_index=True, help_text="Only approved testimonials appear on the public website.")
    is_featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"

    def __str__(self):
        return f"{self.customer_name} ({'Approved' if self.is_approved else 'Pending'})"


class FAQ(models.Model):
    question = models.CharField(max_length=300)
    question_hi = models.CharField(max_length=300, blank=True, default="", verbose_name="Question (Hindi)")
    answer = models.TextField()
    answer_hi = models.TextField(blank=True, default="", verbose_name="Answer (Hindi)")
    category = models.CharField(max_length=80, blank=True, default="General")
    category_hi = models.CharField(max_length=80, blank=True, default="", verbose_name="Category (Hindi)")
    is_published = models.BooleanField(default=True, db_index=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question
