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
    from .translations import normalize_lang, tr, translate_subsidy_line

    _require_module("subsidy")
    lang = normalize_lang(getattr(request, "LANGUAGE_CODE", "en"))
    subsidy = SubsidyContent.get_solo()
    resources = list(GovernmentResource.objects.filter(is_active=True).order_by("display_order", "id"))
    res_hi_map = {
        "pmsuryaghar.gov.in": ("gov_res_1_title", "gov_res_1_org", "gov_res_1_desc"),
        "mnre.gov.in": ("gov_res_2_title", "gov_res_2_org", "gov_res_2_desc"),
        "pib.gov.in": ("gov_res_3_title", "gov_res_3_org", "gov_res_3_desc"),
        "myscheme.gov.in": ("gov_res_4_title", "gov_res_4_org", "gov_res_4_desc"),
        "web.umang.gov.in": ("gov_res_5_title", "gov_res_5_org", "gov_res_5_desc"),
    }
    rtype_hi = {
        "apply": tr("sub_qa_apply", "hi"),
        "vendors": tr("sub_qa_vendors", "hi"),
        "guidelines": tr("sub_qa_guidelines", "hi"),
        "announcements": tr("sub_qa_announcements", "hi"),
        "portal": "आधिकारिक सरकारी पोर्टल",
        "other": "अन्य आधिकारिक संसाधन",
    }
    for r in resources:
        r.display_title = r.title
        r.display_org = r.organization_name
        r.display_desc = r.description
        r.display_type = r.get_resource_type_display()
        if lang == "hi":
            r.display_type = rtype_hi.get(r.resource_type, r.display_type)
            if (r.title_hi or "").strip():
                r.display_title = r.title_hi.strip()
            if (r.organization_name_hi or "").strip():
                r.display_org = r.organization_name_hi.strip()
            if (r.description_hi or "").strip():
                r.display_desc = r.description_hi.strip()
            if not (r.title_hi or "").strip() or not (r.organization_name_hi or "").strip() or not (r.description_hi or "").strip():
                for domain_key, (tk, ok, dk) in res_hi_map.items():
                    if domain_key in (r.url or "").lower():
                        if not (r.title_hi or "").strip():
                            r.display_title = tr(tk, "hi")
                        if not (r.organization_name_hi or "").strip():
                            r.display_org = tr(ok, "hi")
                        if not (r.description_hi or "").strip():
                            r.display_desc = tr(dk, "hi")
                        break

    def _find_verified(rtype):
        return next((r for r in resources if r.resource_type == rtype and r.is_verified), None)

    quick_actions = [
        (tr("sub_qa_apply", lang), "bi-file-earmark-check", _find_verified("apply")),
        (tr("sub_qa_vendors", lang), "bi-patch-check", _find_verified("vendors")),
        (tr("sub_qa_guidelines", lang), "bi-journal-text", _find_verified("guidelines")),
        (tr("sub_qa_announcements", lang), "bi-megaphone", _find_verified("announcements")),
    ]
    def _loc_lines(en_text, hi_text=""):
        if lang == "hi" and (hi_text or "").strip():
            return [ln.strip() for ln in str(hi_text).splitlines() if ln.strip()]
        return [translate_subsidy_line(ln, lang) for ln in str(en_text or "").splitlines() if ln.strip()]

    return render(request, "public/subsidy.html", {
        "subsidy": subsidy,
        "gov_resources": resources,
        "quick_actions": quick_actions,
        "scheme_details_lines": _loc_lines(subsidy.scheme_details, subsidy.scheme_details_hi),
        "eligibility_lines": _loc_lines(subsidy.eligibility_criteria, subsidy.eligibility_criteria_hi),
        "required_documents_lines": _loc_lines(subsidy.required_documents, subsidy.required_documents_hi),
    })


def testimonials_view(request):
    _require_module("testimonials")
    items = Testimonial.objects.filter(is_approved=True).order_by("display_order", "-created_at")
    return render(request, "public/testimonials.html", {"testimonials": items})


def legal_page_view(request, page_type):
    from .legal_formatter import parse_legal_markdown
    from .translations import normalize_lang, tr, translate_subsidy_line

    lang = normalize_lang(getattr(request, "LANGUAGE_CODE", "en"))
    business = BusinessSettings.get_solo()
    mapping = {
        "privacy": (
            tr("nav_privacy", lang),
            tr("legal_privacy_sub", lang, "How we collect, use, and protect your personal information."),
            (business.privacy_policy_hi if lang == "hi" and business.privacy_policy_hi.strip() else business.privacy_policy),
        ),
        "terms": (
            tr("nav_terms", lang),
            tr("legal_terms_sub", lang, "Terms governing your use of our website, tools, and solar services."),
            (business.terms_and_conditions_hi if lang == "hi" and business.terms_and_conditions_hi.strip() else business.terms_and_conditions),
        ),
        "disclaimer": (
            tr("nav_disclaimer", lang),
            tr("legal_disclaimer_sub", lang, "Important notices regarding solar estimates, subsidies, and website information."),
            (business.disclaimer_hi if lang == "hi" and business.disclaimer_hi.strip() else business.disclaimer),
        ),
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
