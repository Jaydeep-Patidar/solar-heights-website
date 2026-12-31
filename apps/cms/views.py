from django.core.paginator import Paginator
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, render

from apps.core.context_processors import get_modules_map
from .models import Product, ProductCategory, Project, Service, ServiceCategory


def _require_module(key: str):
    if not get_modules_map().get(key, True):
        raise Http404("This section is currently disabled.")


def service_list_view(request):
    _require_module("services")
    cat_slug = request.GET.get("category", "").strip()
    qs = Service.objects.filter(is_published=True).select_related("category")
    if cat_slug:
        qs = qs.filter(category__slug=cat_slug)
    categories = ServiceCategory.objects.filter(is_active=True)
    return render(request, "public/services/list.html", {
        "services": qs,
        "categories": categories,
        "active_category": cat_slug,
    })


def service_detail_view(request, slug):
    _require_module("services")
    service = get_object_or_404(Service.objects.select_related("category"), slug=slug, is_published=True)
    related = Service.objects.filter(is_published=True).exclude(pk=service.pk)[:4]
    return render(request, "public/services/detail.html", {"service": service, "related_services": related})


def product_list_view(request):
    _require_module("products")
    cat_slug = request.GET.get("category", "").strip()
    q = request.GET.get("q", "").strip()
    qs = Product.objects.filter(is_published=True).select_related("category").prefetch_related("images")
    if cat_slug:
        qs = qs.filter(category__slug=cat_slug)
    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(brand__icontains=q) | Q(model_number__icontains=q))
    paginator = Paginator(qs, 12)
    page_obj = paginator.get_page(request.GET.get("page"))
    categories = ProductCategory.objects.filter(is_active=True)
    return render(request, "public/products/list.html", {
        "page_obj": page_obj,
        "categories": categories,
        "active_category": cat_slug,
        "q": q,
    })


def product_detail_view(request, slug):
    _require_module("products")
    product = get_object_or_404(
        Product.objects.select_related("category").prefetch_related("images"),
        slug=slug,
        is_published=True,
    )
    related = Product.objects.filter(is_published=True, category=product.category).exclude(pk=product.pk).prefetch_related("images")[:4]
    return render(request, "public/products/detail.html", {"product": product, "related_products": related})


def project_list_view(request):
    _require_module("projects")
    cat = request.GET.get("category", "").strip()
    inst = request.GET.get("type", "").strip()
    qs = Project.objects.filter(is_published=True).prefetch_related("images")
    if cat:
        qs = qs.filter(project_category=cat)
    if inst:
        qs = qs.filter(installation_type=inst)
    paginator = Paginator(qs, 12)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "public/projects/list.html", {
        "page_obj": page_obj,
        "active_category": cat,
        "active_type": inst,
        "categories": Project.CATEGORY_CHOICES,
        "installation_types": Project.INSTALLATION_CHOICES,
    })


def project_detail_view(request, slug):
    _require_module("projects")
    project = get_object_or_404(Project.objects.prefetch_related("images"), slug=slug, is_published=True)
    related = Project.objects.filter(is_published=True).exclude(pk=project.pk).prefetch_related("images")[:4]
    return render(request, "public/projects/detail.html", {"project": project, "related_projects": related})
