import json
from datetime import timedelta
from decimal import Decimal
from urllib.parse import unquote

from django.core.cache import cache
from django.core.management import call_command
from django.test import Client, TestCase
from django.utils import timezone

from apps.accounts.models import User
from apps.cms.models import FAQ, Product, Project, Service, Testimonial
from apps.core.models import BusinessSettings, HomepageSection
from apps.leads.models import ContactEnquiry, Lead
from apps.quotations.models import Quotation, QuotationItem, QuotationSequence
from apps.quotations.pdf import generate_quotation_pdf
from apps.quotations.services import calculate_quotation_totals


class BilingualSupportTests(TestCase):
    def setUp(self):
        cache.clear()
        call_command("seed_defaults")
        self.admin = User.objects.create_user(
            username="bilingual_admin",
            password="StrongPassword@123",
            role=User.Role.ADMIN,
        )
        self.content_mgr = User.objects.create_user(
            username="bilingual_cm",
            password="StrongPassword@123",
            role=User.Role.CONTENT_MANAGER,
        )
        self.service = Service.objects.create(
            title="Residential Solar Setup",
            title_hi="घरेलू सोलर सेटअप",
            short_description="Clean home solar.",
            short_description_hi="घर के लिए साफ सौर ऊर्जा।",
            is_published=True,
        )
        self.product = Product.objects.create(
            name="Solar Panel 550W",
            name_hi="",  # intentionally blank -> must fall back to English
            short_description="High efficiency mono panel.",
            is_published=True,
        )
        self.project = Project.objects.create(
            title="3kW Home Rooftop",
            title_hi="3kW घरेलू रूफटॉप",
            location="Dholana",
            location_hi="ढोलना",
            is_published=True,
        )
        self.faq = FAQ.objects.create(
            question="How long do panels last?",
            question_hi="सोलर पैनल कितने साल चलते हैं?",
            answer="Typically 25 years.",
            answer_hi="आमतौर पर 25 वर्ष।",
            is_published=True,
        )
        self.testimonial = Testimonial.objects.create(
            customer_name="Amit Patidar",
            location="Barnagar",
            message="Great installation experience.",
            message_hi="बहुत ही अच्छा इंस्टॉलेशन अनुभव रहा।",
            is_approved=True,
        )

    def tearDown(self):
        cache.clear()

    def test_all_public_routes_en_hi_and_unprefixed(self):
        routes = [
            "/",
            "/about/",
            "/services/",
            "/products/",
            "/projects/",
            "/calculator/",
            "/subsidy/",
            "/testimonials/",
            "/contact/",
            "/get-a-quote/",
            "/privacy-policy/",
            "/terms-and-conditions/",
            "/disclaimer/",
            "/help/",
        ]
        for path in routes:
            for prefix, expected_lang in (("", "en"), ("/en", "en"), ("/hi", "hi")):
                client = Client()
                url = f"{prefix}{path}" if prefix else path
                resp = client.get(url)
                self.assertEqual(resp.status_code, 200, f"Failed for {url}")
                self.assertContains(resp, f'<html lang="{expected_lang}">', msg_prefix=url)
                self.assertContains(resp, 'hreflang="en"', msg_prefix=url)
                self.assertContains(resp, 'hreflang="hi"', msg_prefix=url)
                self.assertContains(resp, 'hreflang="x-default"', msg_prefix=url)
                self.assertContains(resp, "data-lang-switch=", msg_prefix=url)

    def test_language_cookie_persists_on_hi_visit(self):
        client = Client()
        resp = client.get("/hi/about/")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.cookies.get("solar_lang").value, "hi")
        self.assertContains(resp, "हमारे बारे में")

        # Subsequent unprefixed visit honors cookie
        resp2 = client.get("/services/")
        self.assertEqual(resp2.status_code, 200)
        self.assertContains(resp2, '<html lang="hi">')

        # Switching explicitly to /en/ resets cookie to en
        resp3 = client.get("/en/services/")
        self.assertEqual(resp3.cookies.get("solar_lang").value, "en")
        self.assertContains(resp3, '<html lang="en">')

    def test_hindi_content_and_english_fallback(self):
        client = Client()
        # Populated Hindi field shows in Hindi
        resp_hi_svc = client.get(f"/hi/services/{self.service.slug}/")
        self.assertEqual(resp_hi_svc.status_code, 200)
        self.assertContains(resp_hi_svc, "घरेलू सोलर सेटअप")
        self.assertContains(resp_hi_svc, "घर के लिए साफ सौर ऊर्जा।")

        # Blank Hindi field cleanly falls back to English
        resp_hi_prod = client.get(f"/hi/products/{self.product.slug}/")
        self.assertEqual(resp_hi_prod.status_code, 200)
        self.assertContains(resp_hi_prod, "Solar Panel 550W")
        self.assertContains(resp_hi_prod, "High efficiency mono panel.")

    def test_bilingual_sitemap_contains_en_and_hi(self):
        resp = Client().get("/sitemap.xml")
        self.assertEqual(resp.status_code, 200)
        body = resp.content.decode("utf-8")
        self.assertIn("/en/about/", body)
        self.assertIn("/hi/about/", body)
        self.assertIn(f"/hi/services/{self.service.slug}/", body)

    def test_hindi_unicode_saved_verbatim_contact_and_quote(self):
        client = Client()
        hi_msg = "मुझे 5 किलोवाट का सोलर सिस्टम चाहिए।"
        r1 = client.post("/hi/contact/", {
            "customer_name": "राहुल शर्मा",
            "phone": "9876543210",
            "email": "rahul@example.com",
            "subject": "सोलर पूछताछ",
            "message": hi_msg,
        }, follow=True)
        self.assertEqual(r1.status_code, 200)
        ce = ContactEnquiry.objects.get(phone="9876543210")
        self.assertEqual(ce.language, "hi")
        self.assertEqual(ce.message, hi_msg)
        self.assertEqual(ce.customer_name, "राहुल शर्मा")

        lead = Lead.objects.get(phone="9876543210", enquiry_source=Lead.Source.WEBSITE_CONTACT)
        self.assertEqual(lead.language, "hi")
        self.assertIn(hi_msg, lead.message)

        # English quote form
        r2 = client.post("/en/get-a-quote/", {
            "customer_name": "John Doe",
            "phone": "9876501234",
            "customer_category": "residential",
            "message": "I need a 3kW rooftop system.",
        }, follow=True)
        self.assertEqual(r2.status_code, 200)
        en_lead = Lead.objects.get(phone="9876501234")
        self.assertEqual(en_lead.language, "en")
        self.assertEqual(en_lead.message, "I need a 3kW rooftop system.")

    def test_whatsapp_quick_enquiry_hindi_saves_and_redirects_hindi(self):
        client = Client()
        resp = client.post(
            "/api/whatsapp-enquiry/",
            data=json.dumps({
                "customer_name": "सुनीता पाटीदार",
                "phone": "9826012345",
                "requirement": "Residential Solar",
                "language": "hi",
                "submission_token": "hi-tok-001",
                "source_page_url": "http://testserver/hi/",
            }),
            content_type="application/json",
            HTTP_X_SOLAR_LANG="hi",
        )
        self.assertEqual(resp.status_code, 201)
        data = resp.json()
        self.assertTrue(data["ok"])
        self.assertEqual(data["language"], "hi")
        lead = Lead.objects.get(pk=data["lead_id"])
        self.assertEqual(lead.language, "hi")
        self.assertEqual(lead.customer_name, "सुनीता पाटीदार")
        decoded_wa = unquote(data["whatsapp_url"])
        self.assertIn("नमस्ते", decoded_wa)
        self.assertIn(lead.lead_code, decoded_wa)
        self.assertIn("सुनीता पाटीदार", decoded_wa)

    def test_crm_language_filter_badge_csv_and_rbac(self):
        hi_lead = Lead.objects.create(
            customer_name="मोहन वर्मा",
            phone="9988776655",
            language="hi",
            message="घर के लिए 3 किलोवाट सोलर",
            enquiry_source=Lead.Source.WEBSITE_CONTACT,
        )
        en_lead = Lead.objects.create(
            customer_name="Robert Smith",
            phone="9988776644",
            language="en",
            message="Need 5kW commercial solar",
            enquiry_source=Lead.Source.WEBSITE_QUOTE,
        )

        # Content manager cannot access Lead CRM
        cm_client = Client()
        cm_client.force_login(self.content_mgr)
        self.assertEqual(cm_client.get("/dashboard/leads/").status_code, 403)

        # Admin can see language filter, badges, and CSV export
        admin_client = Client()
        admin_client.force_login(self.admin)
        resp_hi = admin_client.get("/dashboard/leads/?language=hi")
        self.assertEqual(resp_hi.status_code, 200)
        self.assertContains(resp_hi, hi_lead.customer_name)
        self.assertNotContains(resp_hi, en_lead.customer_name)
        self.assertContains(resp_hi, "हिंदी")

        csv_resp = admin_client.get("/dashboard/leads/export/?language=hi")
        self.assertEqual(csv_resp.status_code, 200)
        csv_text = csv_resp.content.decode("utf-8")
        self.assertIn("Language", csv_text)
        self.assertIn("मोहन वर्मा", csv_text)
        self.assertNotIn("Robert Smith", csv_text)

    def test_quotation_language_prefill_and_pdf_generation(self):
        lead = Lead.objects.create(
            customer_name="रामलाल यादव",
            phone="9893001122",
            language="hi",
            customer_category=Lead.CustomerCategory.RESIDENTIAL,
            required_capacity_kw=Decimal("3.00"),
        )
        admin_client = Client()
        admin_client.force_login(self.admin)
        form_resp = admin_client.get(f"/dashboard/quotations/create/?lead={lead.pk}")
        self.assertEqual(form_resp.status_code, 200)
        self.assertEqual(form_resp.context["form"].initial.get("language"), "hi")

        # Build Hindi quotation with PM Surya Ghar enabled & verify payable unchanged
        q = Quotation.objects.create(
            quotation_number=QuotationSequence.next_number(),
            lead=lead,
            language="hi",
            customer_name=lead.customer_name,
            phone=lead.phone,
            customer_category="residential",
            system_capacity_kw=Decimal("3.00"),
            system_type="on_grid",
            validity_date=timezone.localdate() + timedelta(days=15),
            include_pm_surya_ghar=True,
            advance_payment=Decimal("50000.00"),
        )
        q.apply_business_snapshot()
        q.apply_subsidy_snapshot()
        q.save()
        QuotationItem.objects.create(
            quotation=q,
            item_name="3kW Solar System",
            quantity=Decimal("1"),
            unit="Set",
            unit_price=Decimal("180000.00"),
            gst_rate=Decimal("13.80"),
        )
        calculate_quotation_totals(q)
        q.refresh_from_db()
        expected_total = Decimal("204840.00")
        self.assertEqual(q.grand_total, expected_total)
        self.assertEqual(q.remaining_balance, Decimal("154840.00"))
        self.assertEqual(q.subsidy_estimate_amount, Decimal("78000.00"))

        from unittest.mock import patch

        with patch("apps.quotations.pdf._render_hindi_quotation_pdf_html") as mock_html_pdf:
            pdf_hi = generate_quotation_pdf(q)
            mock_html_pdf.assert_not_called()
        self.assertTrue(pdf_hi.startswith(b"%PDF"))
        self.assertGreater(len(pdf_hi), 20000)
        # Ensure bundled Devanagari font is embedded (not missing-glyph fallback)
        self.assertIn(b"NotoSansDevanagari", pdf_hi)

        # Also test English PDF
        q.language = "en"
        pdf_en = generate_quotation_pdf(q)
        self.assertTrue(pdf_en.startswith(b"%PDF"))

    def test_calculator_identical_math_in_both_languages(self):
        client = Client()
        payload = {
            "monthly_bill": "2800",
            "tariff_per_unit": "7",
            "customer_category": "residential",
            "system_type": "on_grid",
        }
        r_en = client.post("/en/calculator/", payload)
        r_hi = client.post("/hi/calculator/", payload)
        self.assertEqual(r_en.status_code, 200)
        self.assertEqual(r_hi.status_code, 200)
        self.assertEqual(
            r_en.context["result"]["recommended_capacity_kw"],
            r_hi.context["result"]["recommended_capacity_kw"],
        )
        self.assertEqual(
            r_en.context["result"]["estimated_installation_cost"],
            r_hi.context["result"]["estimated_installation_cost"],
        )
        self.assertEqual(
            r_en.context["result"]["subsidy"]["estimated_amount"],
            r_hi.context["result"]["subsidy"]["estimated_amount"],
        )
