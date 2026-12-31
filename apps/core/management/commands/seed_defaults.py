import os
from django.core.management.base import BaseCommand
from django.db import transaction

from apps.accounts.models import User
from apps.calculator.models import SolarCalculatorSettings
from apps.cms.models import FAQ, ProductCategory, Service, ServiceCategory
from apps.core.models import (
    BusinessSettings,
    BusinessType,
    EmailSettings,
    GovernmentResource,
    HomepageSection,
    NavigationItem,
    SubsidyContent,
    WebsiteModule,
    WebsiteSEOSettings,
)
from apps.quotations.models import QuotationTemplate


BUSINESS_TYPES = [
    ("Solar Dealership", "Authorized or independent dealership supplying solar systems and equipment.", 1),
    ("Solar Installation Company", "End-to-end solar panel installation and commissioning services.", 2),
    ("Solar Distributor", "Wholesale distribution of solar panels, inverters, and balance-of-system components.", 3),
    ("Solar Manufacturer", "Manufacturing of solar equipment, structures, or accessories.", 4),
    ("Solar EPC Company", "Engineering, Procurement, and Construction (EPC) solar turnkey solutions.", 5),
    ("Solar Consultant", "Energy auditing, solar feasibility, and system sizing advisory.", 6),
    ("Solar Products and Services", "Combined retail solar products and technical services.", 7),
    ("Other / Custom", "Custom solar business model editable from admin.", 8),
]

MODULES = [
    ("services", "Services", "Solar installation and consulting services.", True, True, 1),
    ("products", "Products", "Solar equipment catalog (panels, inverters, batteries, accessories).", True, True, 2),
    ("projects", "Projects", "Completed solar installations and gallery.", True, True, 3),
    ("calculator", "Solar Calculator", "Interactive solar savings and sizing estimator.", True, True, 4),
    ("subsidy", "Subsidy Info", "Configurable government subsidy information page.", True, True, 5),
    ("testimonials", "Testimonials", "Approved customer testimonials.", True, False, 6),
    ("faqs", "FAQs", "Frequently asked questions.", True, False, 7),
    ("quote", "Get a Quote", "Dedicated quotation enquiry form.", True, True, 8),
    ("contact", "Contact", "Contact page and enquiry form.", True, True, 9),
    ("leads", "Lead CRM", "Internal lead management CRM inside dashboard.", True, False, 10),
    ("quotations", "Quotations", "Internal quotation builder and PDF generator.", True, False, 11),
    ("orders", "Orders", "Confirmed sales order management.", True, False, 12),
]

HOMEPAGE_SECTIONS = [
    ("hero", "Power Your Future with Reliable Solar Energy", "Tailored residential, commercial, and industrial solar solutions in Dholana, Barnagar Road, Madhya Pradesh.", "Explore practical solar systems designed to help reduce electricity expenses with transparent consultation and professional support.", "Get a Quote", "/get-a-quote/", "Solar Calculator", "/calculator/", "", True, 1),
    ("segments", "Solar Solutions for Every Segment", "Choose the right solar architecture for your property and load profile.", "", "", "", "", "", "", True, 2),
    ("about_intro", "About Our Solar Business", "Focused on transparent guidance, dependable components, and responsive local support.", "Serving Dholana, Barnagar Road, and nearby areas in Madhya Pradesh with solar product supply, system consultation, and installation assistance.", "Learn More About Us", "/about/", "", "", "", True, 3),
    ("services", "Our Solar Services", "From site assessment and system sizing to installation and ongoing maintenance.", "", "View All Services", "/services/", "", "", "services", True, 4),
    ("products", "Featured Solar Products", "Quality solar equipment categories configurable directly from our catalog.", "", "Explore Products", "/products/", "", "", "products", True, 5),
    ("why_choose_us", "Why Choose Us", "Practical energy solutions built on clarity, honest sizing, and local service.", "Honest System Sizing | We assess actual electricity consumption rather than overselling capacity.\nQuality-Focused Equipment | Clear specifications and manufacturer-backed warranties on every proposal.\nEnd-to-End Guidance | Support from initial consultation and quotation through installation handover.\nResponsive Local Support | Accessible assistance in Dholana, Barnagar Road, and surrounding regions.\nTransparent Quotations | Detailed itemized proposals with clear pricing and GST breakdown.\nSubsidy Documentation Help | Guidance on applicable government schemes subject to official eligibility.", "", "", "", "", "", True, 6),
    ("projects", "Completed Solar Projects", "Explore installations completed across residential, commercial, and industrial sites.", "", "View Project Gallery", "/projects/", "", "", "projects", True, 7),
    ("benefits", "Benefits of Going Solar", "Long-term energy independence and predictable electricity planning.", "Lower Monthly Bills | Offset daytime grid electricity consumption with clean solar generation.\nLow Maintenance | Solar modules have no moving parts and require periodic cleaning and inspection.\nScalable Capacity | Systems can be sized for homes, shops, offices, farms, or factories.\nEnvironmental Impact | Clean renewable energy reduces reliance on conventional fossil-fuel power.", "", "", "", "", "", True, 8),
    ("subsidy", "Government Subsidy Assistance", "Guidance on applicable government solar subsidy schemes subject to verified rules and eligibility.", "We help customers understand official documentation requirements and application steps for eligible rooftop solar schemes. Final approval and subsidy amounts are strictly governed by official government guidelines.", "Check Subsidy Information", "/subsidy/", "", "", "subsidy", True, 9),
    ("testimonials", "Customer Testimonials", "Verified feedback approved by our team.", "", "View Testimonials", "/testimonials/", "", "", "testimonials", True, 10),
    ("faqs", "Frequently Asked Questions", "Clear answers to common questions about solar systems and installation.", "", "", "", "", "", "faqs", True, 11),
    ("contact_cta", "Ready to Explore Solar for Your Property?", "Speak with our team for a site assessment and itemized quotation.", "Share your monthly electricity bill and location to receive a tailored solar recommendation.", "Request Free Quote", "/get-a-quote/", "Contact Us", "/contact/", "quote", True, 12),
]

HEADER_NAV = [
    ("Home", "/", "", 1),
    ("About", "/about/", "", 2),
    ("Services", "/services/", "services", 3),
    ("Products", "/products/", "products", 4),
    ("Projects", "/projects/", "projects", 5),
    ("Calculator", "/calculator/", "calculator", 6),
    ("Subsidy", "/subsidy/", "subsidy", 7),
    ("Contact", "/contact/", "contact", 8),
]

FOOTER_NAV = [
    ("About Us", "/about/", "", 1),
    ("Services", "/services/", "services", 2),
    ("Products", "/products/", "products", 3),
    ("Projects", "/projects/", "projects", 4),
    ("Solar Calculator", "/calculator/", "calculator", 5),
    ("Government Subsidy", "/subsidy/", "subsidy", 6),
    ("Testimonials", "/testimonials/", "testimonials", 7),
    ("Get a Quote", "/get-a-quote/", "quote", 8),
    ("Contact Us", "/contact/", "contact", 9),
]

SERVICES = [
    ("Residential Solar Installation", "bi-house-check", "Custom rooftop solar systems for homes designed to lower monthly electricity bills.", "Installation", True, 1),
    ("Commercial Solar Installation", "bi-building", "Reliable solar systems for shops, offices, schools, clinics, and commercial buildings.", "Installation", True, 2),
    ("Industrial Solar Installation", "bi-buildings", "High-capacity solar power solutions engineered for factories, warehouses, and industrial loads.", "Installation", True, 3),
    ("On-Grid Solar Systems", "bi-plug", "Grid-tied solar systems designed for properties with reliable grid availability and net metering options.", "System Types", True, 4),
    ("Off-Grid Solar Systems", "bi-battery-charging", "Battery-backed standalone solar systems suitable for areas with frequent power outages.", "System Types", False, 5),
    ("Hybrid Solar Systems", "bi-lightning-charge", "Combined grid-connected and battery storage solar systems for continuous power flexibility.", "System Types", False, 6),
    ("Solar Maintenance", "bi-tools", "Periodic cleaning guidance, electrical inspection, inverter checks, and troubleshooting support.", "Support", False, 7),
    ("Solar Consultation", "bi-clipboard-data", "Energy bill analysis, system capacity recommendation, and practical site feasibility advisory.", "Support", False, 8),
    ("Solar System Upgrades", "bi-arrow-up-circle", "Capacity expansion, inverter replacement, and battery upgrades for existing solar setups.", "Support", False, 9),
]

PRODUCT_CATEGORIES = [
    ("Solar Panels", "Mono-PERC, bifacial, and polycrystalline photovoltaic modules.", 1),
    ("Solar Inverters", "On-grid string, off-grid, and hybrid solar inverters.", 2),
    ("Solar Batteries", "Deep-cycle solar tubular and lithium battery storage options.", 3),
    ("Mounting Structures", "Hot-dip galvanized and aluminum rooftop/ground mounting structures.", 4),
    ("Solar Cables", "UV-resistant DC and AC solar cabling solutions.", 5),
    ("Solar Accessories", "ACDB, DCDB, earthing kits, lightning arresters, and connectors.", 6),
    ("Other Solar Equipment", "Additional solar components and custom balance-of-system items.", 7),
]

FAQS = [
    ("How do I know what size solar system I need?", "System size depends on your average monthly electricity consumption, available shade-free roof area, and whether you choose an on-grid, off-grid, or hybrid setup. You can use our Solar Calculator for an initial estimate or request a consultation.", "General", 1),
    ("What is the difference between On-Grid, Off-Grid, and Hybrid solar systems?", "On-grid systems connect directly to the utility grid without batteries and require grid power to operate. Off-grid systems use batteries for standalone backup. Hybrid systems combine grid connectivity with battery storage.", "Systems", 2),
    ("Do you assist with government solar subsidy applications?", "We provide guidance and documentation assistance for applicable government rooftop solar schemes. Eligibility, subsidy amounts, and final approval depend strictly on current government rules and DISCOM verification.", "Subsidy", 3),
    ("How long does solar installation typically take?", "Standard residential rooftop installations typically take a few working days to two weeks from material availability and site readiness, depending on system size, structure requirements, weather, and utility approvals.", "Installation", 4),
    ("Can I request a customized quotation?", "Yes. Use the Get a Quote page or contact us via WhatsApp or phone with your electricity bill details and location to receive a detailed itemized quotation.", "Quotations", 5),
]


class Command(BaseCommand):
    help = "Seed safe, non-destructive default configuration for the Solar Business Platform."

    @transaction.atomic
    def handle(self, *args, **options):
        # 1. Business Types
        type_map = {}
        for name, desc, order in BUSINESS_TYPES:
            bt, _ = BusinessType.objects.get_or_create(
                name=name,
                defaults={"description": desc, "display_order": order, "is_active": True},
            )
            type_map[name] = bt

        # 2. Business Settings singleton
        biz = BusinessSettings.get_solo()
        if not biz.primary_business_type_id:
            biz.primary_business_type = type_map.get("Solar Dealership")
            biz.save()
        if biz.enabled_business_types.count() == 0 and type_map.get("Solar Dealership"):
            biz.enabled_business_types.add(type_map["Solar Dealership"])

        if not biz.about_intro:
            biz.about_intro = (
                "We are a solar dealership based in Dholana, Barnagar Road, Madhya Pradesh, India, "
                "dedicated to providing residential, commercial, and industrial customers with clear "
                "solar energy guidance, quality-focused products, and responsive support."
            )
            biz.mission = "To make practical, transparent solar energy accessible to homes, businesses, and industries across our service region."
            biz.vision = "To be a trusted local partner for dependable renewable energy solutions and long-term customer support."
            biz.values = (
                "Transparency in system sizing and pricing\n"
                "Honest guidance without exaggerated claims\n"
                "Quality-focused equipment and neat workmanship\n"
                "Responsive after-installation assistance"
            )
            biz.expertise = "Residential rooftop solar, commercial energy offset systems, industrial solar planning, on-grid/off-grid/hybrid configurations, and quotation advisory."
            biz.footer_about_text = biz.short_description
            biz.privacy_policy = (
                "We collect contact and enquiry information solely to respond to your solar enquiries, prepare quotations, "
                "and provide requested services. We do not sell your personal details to third parties. "
                "Please update this policy with your official legal counsel before public launch."
            )
            biz.terms_and_conditions = (
                "Website content, calculator estimates, and product specifications are provided for informational purposes. "
                "Final commercial terms, warranties, and pricing are governed by the signed quotation or order agreement."
            )
            biz.disclaimer = (
                "Solar generation, electricity bill savings, and payback estimates depend on location, roof orientation, "
                "shading, tariff changes, equipment, and usage patterns. Government subsidies are strictly subject to "
                "official rules, DISCOM approvals, and verified eligibility."
            )
            biz.save()

        # 3. Singletons
        SubsidyContent.get_solo()
        WebsiteSEOSettings.get_solo()
        EmailSettings.get_solo()
        SolarCalculatorSettings.get_solo()
        QuotationTemplate.get_solo()

        # 3b. Official Government Resources (ONLY verified URLs provided; never invent deep links)
        gov_resources = [
            (
                "PM Surya Ghar National Portal",
                "Government of India — National Rooftop Solar Portal",
                "https://pmsuryaghar.gov.in/",
                "Official national portal for PM Surya Ghar: Muft Bijli Yojana information, online applications, and official scheme services.",
                GovernmentResource.ResourceType.APPLY,
                1,
            ),
            (
                "MNRE Official Website",
                "Ministry of New and Renewable Energy (MNRE), Government of India",
                "https://mnre.gov.in/",
                "Official ministry website publishing renewable energy policies, notifications, and rooftop solar scheme guidelines.",
                GovernmentResource.ResourceType.GUIDELINES,
                2,
            ),
            (
                "PIB Government Announcements",
                "Press Information Bureau (PIB), Government of India",
                "https://pib.gov.in/",
                "Official press releases and latest Government of India announcements.",
                GovernmentResource.ResourceType.ANNOUNCEMENTS,
                3,
            ),
            (
                "MyScheme — PM Surya Ghar",
                "MyScheme, Government of India",
                "https://www.myscheme.gov.in/schemes/pmsgmb",
                "Official government scheme discovery page summarizing PM Surya Ghar: Muft Bijli Yojana details and eligibility.",
                GovernmentResource.ResourceType.GUIDELINES,
                4,
            ),
            (
                "UMANG",
                "National e-Governance Division (NeGD), Government of India",
                "https://web.umang.gov.in/",
                "Unified government platform providing access to eligible central and state government e-services.",
                GovernmentResource.ResourceType.PORTAL,
                5,
            ),
        ]
        for title, org, url, desc, rtype, order in gov_resources:
            GovernmentResource.objects.get_or_create(
                url=url,
                defaults={
                    "title": title,
                    "organization_name": org,
                    "description": desc,
                    "resource_type": rtype,
                    "is_verified": True,
                    "is_active": True,
                    "display_order": order,
                },
            )

        # 4. Website Modules
        for key, label, desc, enabled, show_nav, order in MODULES:
            WebsiteModule.objects.get_or_create(
                key=key,
                defaults={
                    "label": label,
                    "description": desc,
                    "is_enabled": enabled,
                    "show_in_nav": show_nav,
                    "display_order": order,
                },
            )

        # 5. Homepage Sections
        for s_key, title, subtitle, content, cta, cta_url, cta2, cta2_url, mod_key, vis, order in HOMEPAGE_SECTIONS:
            HomepageSection.objects.get_or_create(
                section_key=s_key,
                defaults={
                    "title": title,
                    "subtitle": subtitle,
                    "content": content,
                    "cta_text": cta,
                    "cta_url": cta_url,
                    "secondary_cta_text": cta2,
                    "secondary_cta_url": cta2_url,
                    "related_module_key": mod_key,
                    "is_visible": vis,
                    "display_order": order,
                },
            )

        # 6. Navigation
        if NavigationItem.objects.count() == 0:
            for label, url, mod_key, order in HEADER_NAV:
                NavigationItem.objects.create(label=label, url=url, location="header", module_key=mod_key, display_order=order)
            for label, url, mod_key, order in FOOTER_NAV:
                NavigationItem.objects.create(label=label, url=url, location="footer", module_key=mod_key, display_order=order)

        # 7. Service Categories & Services (only if empty so admin deletions stay deleted)
        if ServiceCategory.objects.count() == 0:
            cat_map = {}
            for idx, name in enumerate(["Installation", "System Types", "Support"], start=1):
                cat_map[name] = ServiceCategory.objects.create(name=name, display_order=idx)
            for title, icon, short_desc, cat_name, featured, order in SERVICES:
                Service.objects.create(
                    title=title,
                    icon_class=icon,
                    short_description=short_desc,
                    description=short_desc,
                    category=cat_map[cat_name],
                    is_featured=featured,
                    is_published=True,
                    display_order=order,
                )

        # 8. Product Categories (only if empty; no fake prices or invented SKUs)
        if ProductCategory.objects.count() == 0:
            for name, desc, order in PRODUCT_CATEGORIES:
                ProductCategory.objects.create(name=name, description=desc, display_order=order)

        # 9. FAQs (only if empty)
        if FAQ.objects.count() == 0:
            for q, a, cat, order in FAQS:
                FAQ.objects.create(question=q, answer=a, category=cat, is_published=True, display_order=order)

        # 10. Optional initial admin from environment variables (never hardcode prod passwords)
        init_pwd = os.environ.get("INIT_ADMIN_PASSWORD", "").strip()
        init_user = os.environ.get("INIT_ADMIN_USERNAME", "admin").strip()
        init_email = os.environ.get("INIT_ADMIN_EMAIL", "admin@example.com").strip()
        if init_pwd and not User.objects.filter(username=init_user).exists():
            User.objects.create_superuser(
                username=init_user,
                email=init_email,
                password=init_pwd,
                role=User.Role.SUPER_ADMIN,
            )
            self.stdout.write(self.style.SUCCESS(f"Created initial Super Admin user: {init_user}"))

        self.stdout.write(self.style.SUCCESS("Default platform configuration seeded successfully."))
