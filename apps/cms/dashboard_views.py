from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from apps.accounts.models import ActivityLog
from apps.accounts.permissions import content_manager_required, log_activity
from .forms import (
    FAQForm,
    ProductCategoryForm,
    ProductForm,
    ProductImageForm,
    ProjectForm,
    ProjectImageForm,
    ServiceCategoryForm,
    ServiceForm,
    TestimonialForm,
)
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


# ---- Services ----
@content_manager_required
def service_list_view(request):
    qs = Service.objects.select_related("category").all()
    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(short_description__icontains=q))
    paginator = Paginator(qs, 20)
    return render(request, "dashboard/cms/service_list.html", {
        "page_obj": paginator.get_page(request.GET.get("page")),
        "q": q,
    })


@content_manager_required
def service_create_view(request):
    if request.method == "POST":
        form = ServiceForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.CREATE, "services", f"Created service '{obj.title}'.", obj=obj, request=request)
            messages.success(request, f"Service '{obj.title}' created.")
            return redirect("dashboard:cms_service_list")
    else:
        form = ServiceForm()
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add Service", "back_url": "dashboard:cms_service_list", "multipart": True})


@content_manager_required
def service_edit_view(request, pk):
    obj = get_object_or_404(Service, pk=pk)
    if request.method == "POST":
        form = ServiceForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.UPDATE, "services", f"Updated service '{obj.title}'.", obj=obj, request=request)
            messages.success(request, f"Service '{obj.title}' updated.")
            return redirect("dashboard:cms_service_list")
    else:
        form = ServiceForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": f"Edit Service: {obj.title}", "back_url": "dashboard:cms_service_list", "multipart": True})


@content_manager_required
def service_delete_view(request, pk):
    obj = get_object_or_404(Service, pk=pk)
    if request.method == "POST":
        title = obj.title
        obj.delete()
        log_activity(request.user, ActivityLog.Action.DELETE, "services", f"Deleted service '{title}'.", request=request)
        messages.success(request, f"Service '{title}' deleted.")
        return redirect("dashboard:cms_service_list")
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": f"Delete Service: {obj.title}", "back_url": "dashboard:cms_service_list"})


# ---- Service Categories ----
@content_manager_required
def service_category_list_view(request):
    return render(request, "dashboard/cms/category_list.html", {
        "items": ServiceCategory.objects.all(),
        "title": "Service Categories",
        "create_url": "dashboard:cms_service_cat_create",
        "edit_url": "dashboard:cms_service_cat_edit",
        "delete_url": "dashboard:cms_service_cat_delete",
    })


@content_manager_required
def service_category_create_view(request):
    if request.method == "POST":
        form = ServiceCategoryForm(request.POST)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f"Category '{obj.name}' created.")
            return redirect("dashboard:cms_service_cat_list")
    else:
        form = ServiceCategoryForm()
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add Service Category", "back_url": "dashboard:cms_service_cat_list"})


@content_manager_required
def service_category_edit_view(request, pk):
    obj = get_object_or_404(ServiceCategory, pk=pk)
    if request.method == "POST":
        form = ServiceCategoryForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, f"Category '{obj.name}' updated.")
            return redirect("dashboard:cms_service_cat_list")
    else:
        form = ServiceCategoryForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": f"Edit Service Category: {obj.name}", "back_url": "dashboard:cms_service_cat_list"})


@content_manager_required
def service_category_delete_view(request, pk):
    obj = get_object_or_404(ServiceCategory, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Service category deleted.")
        return redirect("dashboard:cms_service_cat_list")
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": f"Delete Category: {obj.name}", "back_url": "dashboard:cms_service_cat_list"})


# ---- Product Categories ----
@content_manager_required
def product_category_list_view(request):
    return render(request, "dashboard/cms/category_list.html", {
        "items": ProductCategory.objects.all(),
        "title": "Product Categories",
        "create_url": "dashboard:cms_product_cat_create",
        "edit_url": "dashboard:cms_product_cat_edit",
        "delete_url": "dashboard:cms_product_cat_delete",
    })


@content_manager_required
def product_category_create_view(request):
    if request.method == "POST":
        form = ProductCategoryForm(request.POST)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f"Product category '{obj.name}' created.")
            return redirect("dashboard:cms_product_cat_list")
    else:
        form = ProductCategoryForm()
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add Product Category", "back_url": "dashboard:cms_product_cat_list"})


@content_manager_required
def product_category_edit_view(request, pk):
    obj = get_object_or_404(ProductCategory, pk=pk)
    if request.method == "POST":
        form = ProductCategoryForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, f"Product category '{obj.name}' updated.")
            return redirect("dashboard:cms_product_cat_list")
    else:
        form = ProductCategoryForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": f"Edit Product Category: {obj.name}", "back_url": "dashboard:cms_product_cat_list"})


@content_manager_required
def product_category_delete_view(request, pk):
    obj = get_object_or_404(ProductCategory, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Product category deleted.")
        return redirect("dashboard:cms_product_cat_list")
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": f"Delete Category: {obj.name}", "back_url": "dashboard:cms_product_cat_list"})


# ---- Products ----
@content_manager_required
def product_list_view(request):
    qs = Product.objects.select_related("category").prefetch_related("images").all()
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("category", "").strip()
    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(brand__icontains=q) | Q(model_number__icontains=q))
    if cat:
        qs = qs.filter(category_id=cat)
    paginator = Paginator(qs, 20)
    return render(request, "dashboard/cms/product_list.html", {
        "page_obj": paginator.get_page(request.GET.get("page")),
        "q": q,
        "cat": cat,
        "categories": ProductCategory.objects.all(),
    })


@content_manager_required
def product_create_view(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.CREATE, "products", f"Created product '{obj.name}'.", obj=obj, request=request)
            messages.success(request, f"Product '{obj.name}' created. You can now upload images.")
            return redirect("dashboard:cms_product_images", pk=obj.pk)
    else:
        form = ProductForm()
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add Product", "back_url": "dashboard:cms_product_list"})


@content_manager_required
def product_edit_view(request, pk):
    obj = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=obj)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.UPDATE, "products", f"Updated product '{obj.name}'.", obj=obj, request=request)
            messages.success(request, f"Product '{obj.name}' updated.")
            return redirect("dashboard:cms_product_list")
    else:
        form = ProductForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {
        "form": form,
        "title": f"Edit Product: {obj.name}",
        "back_url": "dashboard:cms_product_list",
        "extra_action_url": ("Manage Images", "dashboard:cms_product_images", obj.pk),
    })


@content_manager_required
def product_images_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductImageForm(request.POST, request.FILES)
        if form.is_valid():
            img = form.save(commit=False)
            img.product = product
            if img.is_primary:
                ProductImage.objects.filter(product=product).update(is_primary=False)
            img.save()
            log_activity(request.user, ActivityLog.Action.CREATE, "products", f"Uploaded image for '{product.name}'.", obj=product, request=request)
            messages.success(request, "Image uploaded.")
            return redirect("dashboard:cms_product_images", pk=product.pk)
    else:
        form = ProductImageForm()
    return render(request, "dashboard/cms/product_images.html", {"product": product, "images": product.images.all(), "form": form})


@content_manager_required
def product_image_delete_view(request, pk):
    img = get_object_or_404(ProductImage, pk=pk)
    product_pk = img.product_id
    if request.method == "POST":
        img.delete()
        messages.success(request, "Image deleted.")
    return redirect("dashboard:cms_product_images", pk=product_pk)


@content_manager_required
def product_delete_view(request, pk):
    obj = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        name = obj.name
        obj.delete()
        log_activity(request.user, ActivityLog.Action.DELETE, "products", f"Deleted product '{name}'.", request=request)
        messages.success(request, f"Product '{name}' deleted.")
        return redirect("dashboard:cms_product_list")
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": f"Delete Product: {obj.name}", "back_url": "dashboard:cms_product_list"})


# ---- Projects ----
@content_manager_required
def project_list_view(request):
    qs = Project.objects.prefetch_related("images").all()
    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(location__icontains=q))
    paginator = Paginator(qs, 20)
    return render(request, "dashboard/cms/project_list.html", {
        "page_obj": paginator.get_page(request.GET.get("page")),
        "q": q,
    })


@content_manager_required
def project_create_view(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.CREATE, "projects", f"Created project '{obj.title}'.", obj=obj, request=request)
            messages.success(request, f"Project '{obj.title}' created. Upload project photos below.")
            return redirect("dashboard:cms_project_images", pk=obj.pk)
    else:
        form = ProjectForm()
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add Project", "back_url": "dashboard:cms_project_list"})


@content_manager_required
def project_edit_view(request, pk):
    obj = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        form = ProjectForm(request.POST, instance=obj)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.UPDATE, "projects", f"Updated project '{obj.title}'.", obj=obj, request=request)
            messages.success(request, f"Project '{obj.title}' updated.")
            return redirect("dashboard:cms_project_list")
    else:
        form = ProjectForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {
        "form": form,
        "title": f"Edit Project: {obj.title}",
        "back_url": "dashboard:cms_project_list",
        "extra_action_url": ("Manage Photos", "dashboard:cms_project_images", obj.pk),
    })


@content_manager_required
def project_images_view(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        form = ProjectImageForm(request.POST, request.FILES)
        if form.is_valid():
            img = form.save(commit=False)
            img.project = project
            if img.is_primary:
                ProjectImage.objects.filter(project=project).update(is_primary=False)
            img.save()
            log_activity(request.user, ActivityLog.Action.CREATE, "projects", f"Uploaded photo for '{project.title}'.", obj=project, request=request)
            messages.success(request, "Project photo uploaded.")
            return redirect("dashboard:cms_project_images", pk=project.pk)
    else:
        form = ProjectImageForm()
    return render(request, "dashboard/cms/project_images.html", {"project": project, "images": project.images.all(), "form": form})


@content_manager_required
def project_image_delete_view(request, pk):
    img = get_object_or_404(ProjectImage, pk=pk)
    project_pk = img.project_id
    if request.method == "POST":
        img.delete()
        messages.success(request, "Project photo deleted.")
    return redirect("dashboard:cms_project_images", pk=project_pk)


@content_manager_required
def project_delete_view(request, pk):
    obj = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        title = obj.title
        obj.delete()
        log_activity(request.user, ActivityLog.Action.DELETE, "projects", f"Deleted project '{title}'.", request=request)
        messages.success(request, f"Project '{title}' deleted.")
        return redirect("dashboard:cms_project_list")
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": f"Delete Project: {obj.title}", "back_url": "dashboard:cms_project_list"})


# ---- Testimonials ----
@content_manager_required
def testimonial_list_view(request):
    items = Testimonial.objects.all()
    return render(request, "dashboard/cms/testimonial_list.html", {"items": items})


@content_manager_required
def testimonial_create_view(request):
    if request.method == "POST":
        form = TestimonialForm(request.POST)
        if form.is_valid():
            obj = form.save()
            log_activity(request.user, ActivityLog.Action.CREATE, "testimonials", f"Added testimonial by '{obj.customer_name}'.", obj=obj, request=request)
            messages.success(request, "Testimonial added.")
            return redirect("dashboard:cms_testimonial_list")
    else:
        form = TestimonialForm()
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add Testimonial", "back_url": "dashboard:cms_testimonial_list"})


@content_manager_required
def testimonial_edit_view(request, pk):
    obj = get_object_or_404(Testimonial, pk=pk)
    if request.method == "POST":
        form = TestimonialForm(request.POST, instance=obj)
        if form.is_valid():
            obj = form.save()
            messages.success(request, "Testimonial updated.")
            return redirect("dashboard:cms_testimonial_list")
    else:
        form = TestimonialForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": f"Edit Testimonial: {obj.customer_name}", "back_url": "dashboard:cms_testimonial_list"})


@content_manager_required
def testimonial_toggle_approval_view(request, pk):
    if request.method == "POST":
        obj = get_object_or_404(Testimonial, pk=pk)
        obj.is_approved = not obj.is_approved
        obj.save(update_fields=["is_approved", "updated_at"])
        messages.success(request, f"Testimonial {'approved' if obj.is_approved else 'hidden'}.")
    return redirect("dashboard:cms_testimonial_list")


@content_manager_required
def testimonial_delete_view(request, pk):
    obj = get_object_or_404(Testimonial, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Testimonial deleted.")
        return redirect("dashboard:cms_testimonial_list")
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": f"Delete Testimonial: {obj.customer_name}", "back_url": "dashboard:cms_testimonial_list"})


# ---- FAQs ----
@content_manager_required
def faq_list_view(request):
    items = FAQ.objects.all()
    return render(request, "dashboard/cms/faq_list.html", {"items": items})


@content_manager_required
def faq_create_view(request):
    if request.method == "POST":
        form = FAQForm(request.POST)
        if form.is_valid():
            obj = form.save()
            messages.success(request, "FAQ created.")
            return redirect("dashboard:cms_faq_list")
    else:
        form = FAQForm()
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Add FAQ", "back_url": "dashboard:cms_faq_list"})


@content_manager_required
def faq_edit_view(request, pk):
    obj = get_object_or_404(FAQ, pk=pk)
    if request.method == "POST":
        form = FAQForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "FAQ updated.")
            return redirect("dashboard:cms_faq_list")
    else:
        form = FAQForm(instance=obj)
    return render(request, "dashboard/generic_form.html", {"form": form, "title": "Edit FAQ", "back_url": "dashboard:cms_faq_list"})


@content_manager_required
def faq_delete_view(request, pk):
    obj = get_object_or_404(FAQ, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "FAQ deleted.")
        return redirect("dashboard:cms_faq_list")
    return render(request, "dashboard/confirm_delete.html", {"object": obj, "title": "Delete FAQ", "back_url": "dashboard:cms_faq_list"})
