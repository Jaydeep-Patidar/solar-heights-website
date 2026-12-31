from django import forms

from .models import (
    FAQ,
    Product,
    ProductCategory,
    ProductImage,
    Project,
    ProjectImage,
    Service,
    ServiceCategory,
    Testimonial,
)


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


class ServiceCategoryForm(forms.ModelForm):
    class Meta:
        model = ServiceCategory
        fields = ["name", "description", "display_order", "is_active"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            "category", "title", "icon_class", "short_description", "description",
            "key_features", "image", "is_featured", "is_published", "display_order",
            "meta_title", "meta_description",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ProductCategoryForm(forms.ModelForm):
    class Meta:
        model = ProductCategory
        fields = ["name", "description", "display_order", "is_active"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "category", "name", "brand", "model_number", "short_description", "description",
            "technical_specifications", "warranty_details", "price", "unit",
            "default_gst_rate", "availability", "is_featured", "is_published",
            "display_order", "meta_title", "meta_description",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ["image", "alt_text", "is_primary", "display_order"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            "title", "location", "system_capacity_kw", "project_category",
            "installation_type", "description", "completion_date",
            "is_featured", "is_published", "display_order",
        ]
        widgets = {
            "completion_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ProjectImageForm(forms.ModelForm):
    class Meta:
        model = ProjectImage
        fields = ["image", "caption", "is_primary", "display_order"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = [
            "customer_name", "location", "customer_type", "rating",
            "message", "is_approved", "is_featured", "display_order",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class FAQForm(forms.ModelForm):
    class Meta:
        model = FAQ
        fields = ["question", "answer", "category", "is_published", "display_order"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)
