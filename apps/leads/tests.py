import json
from urllib.parse import parse_qs, urlparse

from django.core.cache import cache
from django.test import Client, TestCase
from django.urls import reverse

from apps.accounts.models import User
from apps.cms.models import Product, ProductCategory, Service, ServiceCategory
from apps.core.management.commands.seed_defaults import Command as SeedCommand
from apps.core.models import BusinessSettings
from apps.core.utils import normalize_indian_phone
from apps.leads.models import Lead, LeadActivity


class QuickWhatsAppEnquiryTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        SeedCommand().handle()
        biz = BusinessSettings.get_solo()
        biz.business_name = "Solar Heights"
        biz.whatsapp_number = "8959229474"
        biz.save()

        cls.admin = User.objects.create_user(
            username="wa_admin", email="wa_admin@test.com", password="StrongPassword123!", role=User.Role.ADMIN
        )
        cls.sales1 = User.objects.create_user(
            username="wa_sales1", email="wa_s1@test.com", password="StrongPassword123!", role=User.Role.SALES_STAFF
        )
        cls.sales2 = User.objects.create_user(
            username="wa_sales2", email="wa_s2@test.com", password="StrongPassword123!", role=User.Role.SALES_STAFF
        )
        sc = ServiceCategory.objects.create(name="Test Solar Services")
        cls.service = Service.objects.create(category=sc, title="Residential Solar Installation", is_published=True)
        pc = ProductCategory.objects.create(name="Test Panels")
        cls.product = Product.objects.create(category=pc, name="550W Mono PERC Panel", is_published=True)

    def setUp(self):
        cache.clear()
        self.client = Client()
        self.api_url = reverse("leads:whatsapp_enquiry_api")

    def test_indian_phone_normalization(self):
        self.assertEqual(normalize_indian_phone("9876543210"), "9876543210")
        self.assertEqual(normalize_indian_phone("+91 98765-43210"), "9876543210")
        self.assertEqual(normalize_indian_phone("09876543210"), "9876543210")
        self.assertEqual(normalize_indian_phone("919876543210"), "9876543210")
        self.assertEqual(normalize_indian_phone("12345"), "")
        self.assertEqual(normalize_indian_phone("5123456789"), "")
        self.assertEqual(normalize_indian_phone("9876543210123"), "")

    def test_quick_enquiry_saves_and_formats_exact_whatsapp_message(self):
        payload = {
            "customer_name": "Rahul Sharma",
            "phone": "+91 98765-43210",
            "requirement": "Residential Solar",
            "source_page_url": "http://127.0.0.1:8000/services/residential-solar-installation/",
            "source_page_title": "Residential Solar Installation | Solar Heights",
            "interested_service": self.service.pk,
            "submission_token": "tok-quick-001",
        }
        resp = self.client.post(self.api_url, data=json.dumps(payload), content_type="application/json")
        self.assertEqual(resp.status_code, 201)
        data = resp.json()
        self.assertTrue(data["ok"])
        self.assertTrue(data["lead_code"].startswith("SH-"))
        self.assertEqual(data["status"], "New")
        self.assertEqual(data["source"], "Website WhatsApp")

        lead = Lead.objects.get(pk=data["lead_id"])
        self.assertEqual(lead.phone, "9876543210")
        self.assertEqual(lead.enquiry_source, Lead.Source.WEBSITE_WHATSAPP)
        self.assertEqual(lead.status, Lead.Status.NEW)
        self.assertEqual(lead.enquiry_type, "Residential Solar")
        self.assertEqual(lead.customer_category, Lead.CustomerCategory.RESIDENTIAL)
        self.assertEqual(lead.interested_service_id, self.service.pk)
        self.assertEqual(lead.source_page_url, payload["source_page_url"])
        self.assertIn("Residential Solar Installation | Solar Heights", lead.message)
        self.assertTrue(LeadActivity.objects.filter(lead=lead, action="Quick WhatsApp Enquiry").exists())

        parsed = urlparse(data["whatsapp_url"])
        self.assertEqual(parsed.netloc, "wa.me")
        self.assertEqual(parsed.path, "/918959229474")
        wa_text = parse_qs(parsed.query)["text"][0]
        self.assertIn("Hello Solar Heights,", wa_text)
        self.assertIn("Name: Rahul Sharma", wa_text)
        self.assertIn("Mobile: 9876543210", wa_text)
        self.assertIn("Requirement: Residential Solar", wa_text)
        self.assertIn(f"Lead ID: {lead.lead_code}", wa_text)
        self.assertIn("Please contact me.", wa_text)

    def test_requirement_optional_omits_line_when_blank(self):
        resp = self.client.post(
            self.api_url,
            data=json.dumps({
                "customer_name": "Sunita Devi",
                "phone": "9876543211",
                "requirement": "",
                "source_page_url": "http://127.0.0.1:8000/",
                "source_page_title": "Home | Solar Heights",
            }),
            content_type="application/json",
        )
        self.assertEqual(resp.status_code, 201)
        data = resp.json()
        wa_text = parse_qs(urlparse(data["whatsapp_url"]).query)["text"][0]
        self.assertIn("Name: Sunita Devi", wa_text)
        self.assertIn("Mobile: 9876543211", wa_text)
        self.assertIn(f"Lead ID: {data['lead_code']}", wa_text)
        self.assertNotIn("Requirement:", wa_text)

    def test_validation_and_honeypot_block_bad_requests(self):
        bad = self.client.post(
            self.api_url,
            data=json.dumps({"customer_name": "", "phone": "1234", "requirement": ""}),
            content_type="application/json",
        )
        self.assertEqual(bad.status_code, 400)
        self.assertFalse(bad.json()["ok"])
        self.assertIn("customer_name", bad.json()["errors"])
        self.assertIn("phone", bad.json()["errors"])
        self.assertEqual(Lead.objects.count(), 0)

        spam = self.client.post(
            self.api_url,
            data=json.dumps({
                "customer_name": "Bot User",
                "phone": "9876543210",
                "website": "http://spam.invalid",
            }),
            content_type="application/json",
        )
        self.assertEqual(spam.status_code, 400)
        self.assertEqual(Lead.objects.count(), 0)

    def test_duplicate_prevention(self):
        payload = {
            "customer_name": "Anil Verma",
            "phone": "9988776655",
            "requirement": "Commercial Solar",
            "submission_token": "tok-dup-1",
        }
        r1 = self.client.post(self.api_url, data=json.dumps(payload), content_type="application/json")
        self.assertEqual(r1.status_code, 201)
        code1 = r1.json()["lead_code"]

        r2 = self.client.post(self.api_url, data=json.dumps(payload), content_type="application/json")
        self.assertEqual(r2.status_code, 200)
        self.assertTrue(r2.json()["duplicate_prevented"])
        self.assertEqual(r2.json()["lead_code"], code1)
        self.assertEqual(Lead.objects.count(), 1)

        r3 = self.client.post(
            self.api_url,
            data=json.dumps(dict(payload, submission_token="tok-dup-2")),
            content_type="application/json",
        )
        self.assertEqual(r3.status_code, 200)
        self.assertTrue(r3.json()["duplicate_prevented"])
        self.assertEqual(r3.json()["lead_code"], code1)
        self.assertEqual(Lead.objects.count(), 1)

    def test_unconfigured_whatsapp_fails_without_saving(self):
        biz = BusinessSettings.get_solo()
        biz.whatsapp_number = ""
        biz.save()
        cache.clear()

        resp = self.client.post(
            self.api_url,
            data=json.dumps({"customer_name": "No WA", "phone": "9876543210"}),
            content_type="application/json",
        )
        self.assertEqual(resp.status_code, 400)
        self.assertFalse(resp.json()["ok"])
        self.assertEqual(Lead.objects.count(), 0)

    def test_dashboard_displays_quick_whatsapp_leads_and_enforces_rbac(self):
        wa_lead = Lead.objects.create(
            customer_name="WA Quick Customer",
            phone="9811112222",
            enquiry_type="Solar Panel",
            interested_product=self.product,
            message="Quick WhatsApp Enquiry\nRequirement: Solar Panel\nPage Title: 550W Panel",
            enquiry_source=Lead.Source.WEBSITE_WHATSAPP,
            source_page_url="http://127.0.0.1:8000/products/550w/",
            assigned_to=self.sales1,
        )
        self.client.force_login(self.admin)
        list_resp = self.client.get(reverse("dashboard:lead_list") + "?source=website_whatsapp")
        self.assertEqual(list_resp.status_code, 200)
        self.assertContains(list_resp, wa_lead.lead_code)
        self.assertContains(list_resp, "WA Quick Customer")
        self.assertContains(list_resp, "Website WhatsApp")

        detail_resp = self.client.get(reverse("dashboard:lead_detail", args=[wa_lead.pk]))
        self.assertContains(detail_resp, wa_lead.lead_code)
        self.assertContains(detail_resp, "Solar Panel")
        self.assertContains(detail_resp, "tel:9811112222")
        self.assertContains(detail_resp, "https://wa.me/919811112222")

        self.client.force_login(self.sales2)
        self.assertEqual(self.client.get(reverse("dashboard:lead_detail", args=[wa_lead.pk])).status_code, 403)

    def test_modal_only_has_3_fields_and_buttons_wired(self):
        home = self.client.get(reverse("core:home"))
        self.assertContains(home, "Quick WhatsApp Enquiry")
        self.assertContains(home, "Share your basic details and connect with our solar expert on WhatsApp.")
        self.assertContains(home, "Continue to WhatsApp")
        self.assertContains(home, "Solar Calculator Enquiry")
        self.assertNotContains(home, 'id="waEmail"')
        self.assertNotContains(home, 'id="waCity"')
        self.assertNotContains(home, 'id="waMessage"')
        self.assertContains(self.client.get(reverse("leads:contact")), "data-wa-enquiry")
        self.assertContains(self.client.get(reverse("leads:quote")), "data-wa-enquiry")
