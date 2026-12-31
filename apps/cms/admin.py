from django.contrib import admin
from .models import FAQ, Product, ProductCategory, ProductImage, Project, ProjectImage, Service, ServiceCategory, Testimonial


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "category", "availability", "is_featured", "is_published")
    list_filter = ("category", "availability", "is_featured", "is_published")
    search_fields = ("name", "brand", "model_number")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProductImageInline]


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "system_capacity_kw", "project_category", "is_featured", "is_published")
    list_filter = ("project_category", "installation_type", "is_featured", "is_published")
    search_fields = ("title", "location")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ProjectImageInline]


admin.site.register(ServiceCategory)
admin.site.register(Service)
admin.site.register(ProductCategory)
admin.site.register(Testimonial)
admin.site.register(FAQ)
