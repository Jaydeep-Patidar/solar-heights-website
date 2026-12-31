from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse

from apps.cms.models import FAQ, Product, Project, Service, Testimonial
from .context_processors import get_modules_map
from .models import BusinessSettings, GovernmentResource, HomepageSection, SubsidyContent, WebsiteSEOSettings


def _require_module(key: str):
    if not get_modules_map().get(key, True):
        raise Http404("This section is currently disabled.")


def home_view(request):
    mods = get_modules_map()
    raw_sections = HomepageSection.objects.filter(is_visible=True).order_by("display_order", "id")
    sections = []
    for sec in raw_sections:
        if sec.related_module_key and not mods.get(sec.related_module_key, True):
            continue
        sections.append(sec)

    featured_services = Service.objects.filter(is_published=True).order_by("-is_featured", "display_order")[:6] if mods.get("services", True) else []
    featured_products = Product.objects.filter(is_published=True).prefetch_related("images").select_related("category").order_by("-is_featured", "display_order")[:6] if mods.get("products", True) else []
    featured_projects = Project.objects.filter(is_published=True).prefetch_related("images").order_by("-is_featured", "display_order", "-completion_date")[:6] if mods.get("projects", True) else []
    testimonials = Testimonial.objects.filter(is_approved=True).order_by("-is_featured", "display_order", "-created_at")[:6] if mods.get("testimonials", True) else []
    faqs = FAQ.objects.filter(is_published=True).order_by("display_order", "id")[:8] if mods.get("faqs", True) else []
    subsidy = SubsidyContent.get_solo() if mods.get("subsidy", True) else None

    return render(request, "public/home.html", {
        "sections": sections,
        "featured_services": featured_services,
        "featured_products": featured_products,
        "featured_projects": featured_projects,
        "testimonials": testimonials,
        "faqs": faqs,
        "subsidy": subsidy,
    })


def about_view(request):
    business = BusinessSettings.get_solo()
    return render(request, "public/about.html", {"business": business})


def subsidy_view(request):
    _require_module("subsidy")
    subsidy = SubsidyContent.get_solo()
    resources = GovernmentResource.objects.filter(is_active=True).order_by("display_order", "id")
    quick_actions = [
        ("Apply for Subsidy", "bi-file-earmark-check", resources.filter(resource_type="apply", is_verified=True).first()),
        ("Check Registered Vendors", "bi-patch-check", resources.filter(resource_type="vendors", is_verified=True).first()),
        ("Scheme Guidelines", "bi-journal-text", resources.filter(resource_type="guidelines", is_verified=True).first()),
        ("Latest Announcements", "bi-megaphone", resources.filter(resource_type="announcements", is_verified=True).first()),
    ]
    return render(request, "public/subsidy.html", {
        "subsidy": subsidy,
        "gov_resources": resources,
        "quick_actions": quick_actions,
    })


def testimonials_view(request):
    _require_module("testimonials")
    items = Testimonial.objects.filter(is_approved=True).order_by("display_order", "-created_at")
    return render(request, "public/testimonials.html", {"testimonials": items})


def legal_page_view(request, page_type):
    from .legal_formatter import parse_legal_markdown

    business = BusinessSettings.get_solo()
    mapping = {
        "privacy": ("Privacy Policy", "How we collect, use, and protect your personal information.", business.privacy_policy),
        "terms": ("Terms & Conditions", "Terms governing your use of our website, tools, and solar services.", business.terms_and_conditions),
        "disclaimer": ("Disclaimer", "Important notices regarding solar estimates, subsidies, and website information.", business.disclaimer),
    }
    if page_type not in mapping:
        raise Http404
    title, subtitle, raw_content = mapping[page_type]
    parsed = parse_legal_markdown(raw_content, page_title=title, business=business)
    return render(request, "public/legal.html", {
        "page_type": page_type,
        "page_title": title,
        "page_subtitle": subtitle,
        "legal_html": parsed["html"],
        "legal_toc": parsed["toc"],
        "last_updated": parsed["last_updated"],
        "has_content": bool((raw_content or "").strip()),
    })


def help_customer_view(request):
    """Public Help & User Guide — Customer-facing instructions ONLY (no internal admin docs)."""
    return render(request, "public/help.html", {"modules": get_modules_map()})


def robots_txt_view(request):
    seo = WebsiteSEOSettings.get_solo()
    sitemap_url = request.build_absolute_uri(reverse("django.contrib.sitemaps.views.sitemap"))
    lines = [
        "User-agent: *",
        "Disallow: /dashboard/",
        "Disallow: /admin/",
        "Disallow: /accounts/",
        f"Sitemap: {sitemap_url}",
    ]
    if seo.robots_txt_extra:
        lines.append(seo.robots_txt_extra.strip())
    return HttpResponse("\n".join(lines), content_type="text/plain")


def custom_404(request, exception):
    return render(request, "errors/404.html", status=404)


def custom_403(request, exception):
    return render(request, "errors/403.html", status=403)


def custom_500(request):
    return render(request, "errors/500.html", status=500)
