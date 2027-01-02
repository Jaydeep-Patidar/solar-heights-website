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
        fields = ["name", "name_hi", "description", "description_hi", "display_order", "is_active"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            "category", "title", "title_hi", "icon_class",
            "short_description", "short_description_hi",
            "description", "description_hi",
            "key_features", "key_features_hi",
            "image", "is_featured", "is_published", "display_order",
            "meta_title", "meta_title_hi", "meta_description", "meta_description_hi",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ProductCategoryForm(forms.ModelForm):
    class Meta:
        model = ProductCategory
        fields = ["name", "name_hi", "description", "description_hi", "display_order", "is_active"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "category", "name", "name_hi", "brand", "model_number",
            "short_description", "short_description_hi",
            "description", "description_hi",
            "technical_specifications", "warranty_details", "warranty_details_hi",
            "price", "unit", "default_gst_rate", "availability", "is_featured", "is_published",
            "display_order", "meta_title", "meta_title_hi", "meta_description", "meta_description_hi",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ["image", "alt_text", "alt_text_hi", "is_primary", "display_order"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            "title", "title_hi", "location", "location_hi", "system_capacity_kw",
            "project_category", "installation_type", "description", "description_hi",
            "completion_date", "is_featured", "is_published", "display_order",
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
        fields = ["image", "caption", "caption_hi", "is_primary", "display_order"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = [
            "customer_name", "location", "location_hi", "customer_type", "customer_type_hi",
            "rating", "message", "message_hi", "is_approved", "is_featured", "display_order",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)


class FAQForm(forms.ModelForm):
    class Meta:
        model = FAQ
        fields = ["question", "question_hi", "answer", "answer_hi", "category", "category_hi", "is_published", "display_order"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _style(self)
