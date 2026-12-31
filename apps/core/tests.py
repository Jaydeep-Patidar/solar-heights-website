import io
import tempfile
from datetime import timedelta
from decimal import Decimal
from unittest.mock import patch

from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from PIL import Image

from apps.accounts.models import ActivityLog, User
from apps.calculator.models import SolarCalculatorSettings
from apps.calculator.services import calculate_solar_estimate
from apps.cms.models import FAQ, Product, ProductCategory, Project, Service, Testimonial
from apps.core.management.commands.seed_defaults import Command as SeedCommand
from apps.core.models import BusinessSettings, BusinessType, EmailSettings, WebsiteModule
from apps.core.utils import build_whatsapp_url, format_inr
from apps.leads.models import FollowUp, Lead
from apps.quotations.models import Quotation, QuotationItem, QuotationSequence, QuotationTemplate, SalesOrder
from apps.quotations.pdf import generate_quotation_pdf
from apps.quotations.services import calculate_quotation_totals, convert_quotation_to_order


def make_test_image(name="test.png", size=(120, 80), color=(11, 61, 94)):
    buf = io.BytesIO()
    img = Image.new("RGB", size, color)
    img.save(buf, format="PNG")
    return SimpleUploadedFile(name, buf.getvalue(), content_type="image/png")


_TEST_MEDIA_DIR = tempfile.mkdtemp(prefix="solar_test_media_")


@override_settings(MEDIA_ROOT=_TEST_MEDIA_DIR)
class SolarPlatformTestSuite(TestCase):
    @classmethod
    def setUpTestData(cls):
        SeedCommand().handle()
        cls.super_admin = User.objects.create_superuser(
            username="super", email="super@test.com", password="StrongPassword123!", role=User.Role.SUPER_ADMIN
        )
        cls.admin = User.objects.create_user(
            username="adm", email="adm@test.com", password="StrongPassword123!", role=User.Role.ADMIN
        )
        cls.content_mgr = User.objects.create_user(
            username="cmgr", email="cmgr@test.com", password="StrongPassword123!", role=User.Role.CONTENT_MANAGER
        )
        cls.sales_1 = User.objects.create_user(
            username="sales1", email="s1@test.com", password="StrongPassword123!", role=User.Role.SALES_STAFF
        )
        cls.sales_2 = User.objects.create_user(
            username="sales2", email="s2@test.com", password="StrongPassword123!", role=User.Role.SALES_STAFF
        )

    def setUp(self):
        cache.clear()
        self.client = Client()

    def test_public_pages_load_and_seo(self):
        urls = [
            reverse("core:home"),
            reverse("core:about"),
            reverse("cms:service_list"),
            reverse("cms:product_list"),
            reverse("cms:project_list"),
            reverse("calculator:index"),
            reverse("core:subsidy"),
            reverse("core:testimonials"),
            reverse("leads:contact"),
            reverse("leads:quote"),
            reverse("core:privacy"),
            reverse("core:terms"),
            reverse("core:disclaimer"),
            reverse("core:robots_txt"),
            "/sitemap.xml",
        ]
        for url in urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f"Failed on {url}")

        # Unknown URL returns 404
        resp_404 = self.client.get("/does-not-exist-xyz/")
        self.assertEqual(resp_404.status_code, 404)

    def test_whatsapp_url_and_inr_formatting(self):
        self.assertEqual(build_whatsapp_url("8959229474", "Hello Solar"), "https://wa.me/918959229474?text=Hello%20Solar")
        self.assertEqual(format_inr(Decimal("125000.5")), "₹1,25,000.50")
        self.assertEqual(format_inr(Decimal("950")), "₹950.00")

    def test_dynamic_module_disable_preserves_data(self):
        self.assertTrue(Service.objects.exists())
        count_before = Service.objects.count()

        mod = WebsiteModule.objects.get(key="services")
        mod.is_enabled = False
        mod.save()
        cache.clear()

        # Public page returns 404 when module disabled, records untouched
        resp = self.client.get(reverse("cms:service_list"))
        self.assertEqual(resp.status_code, 404)
        self.assertEqual(Service.objects.count(), count_before)

        # Nav link hidden on homepage
        home_resp = self.client.get(reverse("core:home"))
        self.assertNotContains(home_resp, 'href="/services/"')

        # Re-enable restores access
        mod.is_enabled = True
        mod.save()
        cache.clear()
        self.assertEqual(self.client.get(reverse("cms:service_list")).status_code, 200)

    def test_business_type_and_settings_dynamic(self):
        epc = BusinessType.objects.get(name="Solar EPC Company")
        biz = BusinessSettings.get_solo()
        biz.business_name = "Test Solar Works"
        biz.primary_business_type = epc
        biz.save()
        cache.clear()

        resp = self.client.get(reverse("core:home"))
        self.assertContains(resp, "Test Solar Works")
        self.assertContains(resp, "Solar EPC Company")

    def test_unapproved_testimonial_hidden(self):
        Testimonial.objects.create(customer_name="Hidden Person", message="Pending feedback", is_approved=False)
        Testimonial.objects.create(customer_name="Approved Person", message="Approved feedback", is_approved=True)
        resp = self.client.get(reverse("core:testimonials"))
        self.assertNotContains(resp, "Hidden Person")
        self.assertContains(resp, "Approved Person")

    def test_cms_product_and_project_image_upload(self):
        self.client.force_login(self.content_mgr)
        cat = ProductCategory.objects.first()
        product = Product.objects.create(category=cat, name="540W Mono PERC Panel", brand="TestBrand")
        resp = self.client.post(
            reverse("dashboard:cms_product_images", args=[product.pk]),
            {"image": make_test_image("panel.png"), "alt_text": "Solar panel", "is_primary": "on", "display_order": 0},
        )
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(product.images.count(), 1)

        project = Project.objects.create(title="5kW Home Rooftop", location="Dholana", system_capacity_kw=Decimal("5.00"))
        resp_p = self.client.post(
            reverse("dashboard:cms_project_images", args=[project.pk]),
            {"image": make_test_image("roof.png"), "caption": "Completed array", "is_primary": "on", "display_order": 0},
        )
        self.assertEqual(resp_p.status_code, 302)
        self.assertEqual(project.images.count(), 1)

    def test_enquiry_forms_honeypot_and_duplicate_detection(self):
        # Valid quote submission
        resp = self.client.post(reverse("leads:quote"), {
            "customer_name": "Ramesh Patel",
            "phone": "9876543210",
            "email": "ramesh@example.com",
            "city": "Dholana",
            "customer_category": "residential",
            "monthly_electricity_bill": "4000",
            "message": "Need rooftop quote",
        })
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(Lead.objects.count(), 1)
        lead1 = Lead.objects.first()
        self.assertFalse(lead1.is_possible_duplicate)

        # Duplicate phone flagged
        self.client.post(reverse("leads:contact"), {
            "customer_name": "Ramesh Patel",
            "phone": "9876543210",
            "message": "Second enquiry",
        })
        self.assertEqual(Lead.objects.count(), 2)
        lead2 = Lead.objects.order_by("-id").first()
        self.assertTrue(lead2.is_possible_duplicate)

        # Honeypot spam blocked
        self.client.post(reverse("leads:contact"), {
            "customer_name": "Spam Bot",
            "phone": "9999999999",
            "message": "Buy cheap links",
            "website": "http://spam.example.com",
        })
        self.assertEqual(Lead.objects.count(), 2)

    def test_rbac_enforcement(self):
        lead_s1 = Lead.objects.create(customer_name="S1 Customer", phone="9000000001", assigned_to=self.sales_1)
        lead_s2 = Lead.objects.create(customer_name="S2 Customer", phone="9000000002", assigned_to=self.sales_2)

        # Anonymous redirected to login
        self.assertEqual(self.client.get(reverse("dashboard:home")).status_code, 302)

        # Content manager forbidden from leads, users, business settings
        self.client.force_login(self.content_mgr)
        self.assertEqual(self.client.get(reverse("dashboard:lead_list")).status_code, 403)
        self.assertEqual(self.client.get(reverse("accounts:user_list")).status_code, 403)
        self.assertEqual(self.client.get(reverse("dashboard:business_settings")).status_code, 403)
        self.assertEqual(self.client.get(reverse("dashboard:cms_service_list")).status_code, 200)

        # Sales staff sees own lead, denied other's lead & users
        self.client.force_login(self.sales_1)
        self.assertEqual(self.client.get(reverse("dashboard:lead_detail", args=[lead_s1.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse("dashboard:lead_detail", args=[lead_s2.pk])).status_code, 403)
        self.assertEqual(self.client.get(reverse("accounts:user_list")).status_code, 403)

        # Admin accesses all leads, denied super-admin user management
        self.client.force_login(self.admin)
        self.assertEqual(self.client.get(reverse("dashboard:lead_detail", args=[lead_s2.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse("accounts:user_list")).status_code, 403)

        # Super admin accesses everything
        self.client.force_login(self.super_admin)
        self.assertEqual(self.client.get(reverse("accounts:user_list")).status_code, 200)
        self.assertEqual(self.client.get(reverse("dashboard:business_settings")).status_code, 200)

    def test_lead_followup_and_csv_export(self):
        lead = Lead.objects.create(customer_name="CSV Customer", phone="9123456789", assigned_to=self.sales_1)
        FollowUp.objects.create(lead=lead, assigned_to=self.sales_1, due_date=timezone.localdate() + timedelta(days=2), remarks="Call back")
        self.client.force_login(self.sales_1)
        resp = self.client.get(reverse("dashboard:lead_export"))
        self.assertEqual(resp.status_code, 200)
        self.assertIn("text/csv", resp["Content-Type"])
        self.assertContains(resp, "CSV Customer")

    def test_solar_calculator_backend_logic(self):
        cfg = SolarCalculatorSettings.get_solo()
        res = calculate_solar_estimate(
            monthly_bill=4000,
            tariff_per_unit=8,
            customer_category="residential",
            system_type="on_grid",
            settings_obj=cfg,
        )
        self.assertGreater(res["recommended_capacity_kw"], 0)
        self.assertGreater(res["number_of_panels"], 0)
        self.assertGreater(res["estimated_monthly_savings"], 0)
        self.assertTrue(res["subsidy"]["enabled"])
        self.assertFalse(res["subsidy"]["is_scheme_verified"])

        # API test
        resp = self.client.post(reverse("calculator:api_estimate"), {
            "monthly_consumption_kwh": "500",
            "customer_category": "commercial",
            "system_type": "on_grid",
        })
        self.assertEqual(resp.status_code, 200)
        self.assertIn("recommended_capacity_kw", resp.json())

        # Missing bill & units returns 400
        resp_bad = self.client.post(reverse("calculator:api_estimate"), {
            "customer_category": "residential",
            "system_type": "on_grid",
        })
        self.assertEqual(resp_bad.status_code, 400)

    def test_quotation_calculations_exclusive_inclusive_and_numbering(self):
        n1 = QuotationSequence.next_number()
        n2 = QuotationSequence.next_number()
        self.assertNotEqual(n1, n2)
        self.assertTrue(n1.startswith("SOL-"))

        q = Quotation.objects.create(
            quotation_number=n1,
            customer_name="Mahesh Sharma",
            phone="9876500001",
            address="Barnagar Road, धोलणा",
            city="Dholana",
            quotation_date=timezone.localdate(),
            validity_date=timezone.localdate() + timedelta(days=15),
            tax_mode="exclusive",
            additional_discount=Decimal("500.00"),
            transportation_charges=Decimal("2000.00"),
            subsidy_estimate_amount=Decimal("30000.00"),
            created_by=self.admin,
        )
        q.apply_business_snapshot()
        q.save()

        # Item 1: 10 x 15000 = 150000, flat disc 5000 -> 145000, GST 12%
        QuotationItem.objects.create(
            quotation=q, item_name="Solar Panels 540W", quantity=Decimal("10"),
            unit="Nos", unit_price=Decimal("15000.00"), discount_type="flat",
            discount_value=Decimal("5000.00"), gst_rate=Decimal("12.00"),
        )
        # Item 2: 1 x 50000 = 50000, 10% disc -> 45000, GST 18%
        QuotationItem.objects.create(
            quotation=q, item_name="Solar Inverter 5kW", quantity=Decimal("1"),
            unit="Nos", unit_price=Decimal("50000.00"), discount_type="percent",
            discount_value=Decimal("10.00"), gst_rate=Decimal("18.00"),
        )

        calculate_quotation_totals(q)
        q.refresh_from_db()
        self.assertEqual(q.subtotal, Decimal("200000.00"))
        self.assertEqual(q.item_discount_total, Decimal("10000.00"))
        self.assertEqual(q.taxable_amount, Decimal("189500.00"))
        # Subsidy must NOT be subtracted from grand total
        self.assertGreater(q.grand_total, Decimal("210000.00"))
        self.assertEqual(q.tax_breakdowns.count(), 2)

        # Tax-inclusive check
        q2 = Quotation.objects.create(
            quotation_number=n2,
            customer_name="Inclusive Test",
            phone="9876500002",
            quotation_date=timezone.localdate(),
            validity_date=timezone.localdate() + timedelta(days=15),
            tax_mode="inclusive",
        )
        QuotationItem.objects.create(
            quotation=q2, item_name="Battery", quantity=Decimal("1"),
            unit="Nos", unit_price=Decimal("11800.00"), gst_rate=Decimal("18.00"),
        )
        calculate_quotation_totals(q2)
        q2.refresh_from_db()
        self.assertEqual(q2.taxable_amount, Decimal("10000.00"))
        self.assertEqual(q2.gst_total, Decimal("1800.00"))
        self.assertEqual(q2.grand_total, Decimal("11800.00"))

    def test_quotation_snapshot_and_multipage_pdf_and_share_link(self):
        biz = BusinessSettings.get_solo()
        biz.business_name = "Original Solar Co"
        biz.save()
        cache.clear()

        q = Quotation.objects.create(
            quotation_number=QuotationSequence.next_number(),
            customer_name="सुनील वर्मा",
            phone="9876540000",
            address="Dholana, Barnagar Road, MP",
            quotation_date=timezone.localdate(),
            validity_date=timezone.localdate() + timedelta(days=15),
            status=Quotation.Status.SENT,
            created_by=self.admin,
        )
        q.apply_business_snapshot()
        q.save()

        # Add 28 line items to force multi-page A4 PDF pagination
        for i in range(1, 29):
            QuotationItem.objects.create(
                quotation=q, item_name=f"Solar Component #{i}", description="Heavy duty outdoor grade",
                quantity=Decimal("2"), unit="Nos", unit_price=Decimal("1250.00"), gst_rate=Decimal("18.00"),
            )
        calculate_quotation_totals(q)

        # Change live business name — historical quotation snapshot must remain unchanged
        biz.business_name = "Renamed Solar Corp"
        biz.save()
        cache.clear()
        q.refresh_from_db()
        self.assertEqual(q.snapshot_business_name, "Original Solar Co")

        pdf_bytes = generate_quotation_pdf(q)
        self.assertTrue(pdf_bytes.startswith(b"%PDF-"))
        self.assertGreater(len(pdf_bytes), 3000)

        # Share token link tracks VIEWED only when opened by unauthenticated customer
        token = q.get_share_token()
        share_url = reverse("quotations:shared_pdf", kwargs={"token": token})
        resp = self.client.get(share_url)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp["Content-Type"], "application/pdf")
        q.refresh_from_db()
        self.assertEqual(q.status, Quotation.Status.VIEWED)
        self.assertIsNotNone(q.viewed_at)

        # Tampered token rejected
        self.assertEqual(self.client.get(reverse("quotations:shared_pdf", kwargs={"token": token + "bad"})).status_code, 404)

    def test_quotation_to_order_conversion_prevents_duplicates(self):
        lead = Lead.objects.create(customer_name="Order Customer", phone="9111222333", assigned_to=self.admin)
        q = Quotation.objects.create(
            quotation_number=QuotationSequence.next_number(),
            lead=lead,
            customer_name=lead.customer_name,
            phone=lead.phone,
            quotation_date=timezone.localdate(),
            validity_date=timezone.localdate() + timedelta(days=15),
            status=Quotation.Status.DRAFT,
            grand_total=Decimal("150000.00"),
            created_by=self.admin,
        )
        # Draft cannot convert
        with self.assertRaises(ValueError):
            convert_quotation_to_order(q, user=self.admin)

        q.status = Quotation.Status.ACCEPTED
        q.save()
        order1, created1 = convert_quotation_to_order(q, user=self.admin)
        order2, created2 = convert_quotation_to_order(q, user=self.admin)
        self.assertTrue(created1)
        self.assertFalse(created2)
        self.assertEqual(order1.pk, order2.pk)
        self.assertEqual(SalesOrder.objects.count(), 1)
        lead.refresh_from_db()
        self.assertEqual(lead.status, Lead.Status.CONVERTED)

    def test_lead_to_quotation_prefill_view(self):
        lead = Lead.objects.create(
            customer_name="Prefill Buyer", phone="9988776655", email="prefill@test.com",
            city="Barnagar", address="Main Road", customer_category="commercial",
            assigned_to=self.sales_1,
        )
        self.client.force_login(self.sales_1)
        resp = self.client.get(reverse("dashboard:quotation_create") + f"?lead={lead.pk}")
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Prefill Buyer")
        self.assertContains(resp, "9988776655")

    def test_email_unconfigured_fails_honestly(self):
        q = Quotation.objects.create(
            quotation_number=QuotationSequence.next_number(),
            customer_name="Email Test",
            phone="9876511111",
            email="cust@example.com",
            quotation_date=timezone.localdate(),
            validity_date=timezone.localdate() + timedelta(days=10),
            created_by=self.admin,
        )
        q.apply_business_snapshot()
        q.save()
        self.client.force_login(self.admin)
        resp = self.client.post(reverse("dashboard:quotation_email", args=[q.pk]), {"recipient_email": "cust@example.com"}, follow=True)
        self.assertContains(resp, "SMTP email is not configured")
        self.assertTrue(q.activity_logs.filter(action="Email Failed").exists())

    @patch("apps.quotations.dashboard_views.send_platform_email", return_value=(True, ""))
    def test_email_configured_marks_sent_and_logs(self, mock_send):
        q = Quotation.objects.create(
            quotation_number=QuotationSequence.next_number(),
            customer_name="Email Success",
            phone="9876522222",
            email="ok@example.com",
            quotation_date=timezone.localdate(),
            validity_date=timezone.localdate() + timedelta(days=10),
            created_by=self.admin,
        )
        q.apply_business_snapshot()
        q.save()
        self.client.force_login(self.admin)
        resp = self.client.post(reverse("dashboard:quotation_email", args=[q.pk]), {"recipient_email": "ok@example.com"}, follow=True)
        self.assertContains(resp, "emailed successfully")
        mock_send.assert_called_once()
        q.refresh_from_db()
        self.assertEqual(q.status, Quotation.Status.SENT)
        self.assertTrue(q.activity_logs.filter(action="Email Sent").exists())

    def test_security_and_financial_validation_fixes(self):
        from apps.quotations.forms import QuotationForm, QuotationItemForm, QuotationPaymentForm

        # Negative quotation charges/advance and invalid validity date rejected
        bad_q = QuotationForm(data={
            "tax_mode": "exclusive",
            "customer_name": "Validation User",
            "phone": "9876543210",
            "customer_category": "residential",
            "quotation_date": timezone.localdate().isoformat(),
            "validity_date": (timezone.localdate() - timedelta(days=1)).isoformat(),
            "system_type": "on_grid",
            "additional_discount": "-100",
            "advance_payment": "-50",
        })
        self.assertFalse(bad_q.is_valid())
        self.assertIn("validity_date", bad_q.errors)
        self.assertIn("additional_discount", bad_q.errors)
        self.assertIn("advance_payment", bad_q.errors)

        # Negative/zero item quantity, >100% GST, >100% percent discount rejected
        bad_item = QuotationItemForm(data={
            "item_name": "Panel",
            "quantity": "0",
            "unit": "Nos",
            "unit_price": "-10",
            "discount_type": "percent",
            "discount_value": "150",
            "gst_rate": "120",
            "display_order": "0",
        })
        self.assertFalse(bad_item.is_valid())
        self.assertIn("quantity", bad_item.errors)
        self.assertIn("unit_price", bad_item.errors)
        self.assertIn("discount_value", bad_item.errors)
        self.assertIn("gst_rate", bad_item.errors)

        # Zero payment rejected
        bad_pay = QuotationPaymentForm(data={
            "amount": "0",
            "payment_date": timezone.localdate().isoformat(),
            "method": "upi",
        })
        self.assertFalse(bad_pay.is_valid())
        self.assertIn("amount", bad_pay.errors)

        # CSV formula injection neutralized
        Lead.objects.create(customer_name="=CMD|' /C calc'!A0", phone="9001112223", assigned_to=self.admin)
        self.client.force_login(self.admin)
        csv_resp = self.client.get(reverse("dashboard:lead_export"))
        self.assertEqual(csv_resp.status_code, 200)
        self.assertContains(csv_resp, "'=CMD|")

        # Real POST to quotation_create without display_order field succeeds
        post_resp = self.client.post(reverse("dashboard:quotation_create"), {
            "tax_mode": "exclusive",
            "customer_name": "Browser Flow Test",
            "phone": "9876543210",
            "customer_category": "residential",
            "quotation_date": timezone.localdate().isoformat(),
            "validity_date": (timezone.localdate() + timedelta(days=15)).isoformat(),
            "system_capacity_kw": "3.00",
            "system_type": "on_grid",
            "additional_discount": "0",
            "additional_charges": "0",
            "transportation_charges": "0",
            "advance_payment": "50000",
            "include_pm_surya_ghar": "on",
            "items-TOTAL_FORMS": "1",
            "items-INITIAL_FORMS": "0",
            "items-MIN_NUM_FORMS": "0",
            "items-MAX_NUM_FORMS": "1000",
            "items-0-item_name": "3kW Kit",
            "items-0-quantity": "1",
            "items-0-unit": "Set",
            "items-0-unit_price": "180000",
            "items-0-discount_type": "flat",
            "items-0-discount_value": "0",
            "items-0-gst_rate": "12",
        })
        self.assertEqual(post_resp.status_code, 302)
        created_q = Quotation.objects.get(customer_name="Browser Flow Test")
        self.assertEqual(created_q.grand_total, Decimal("201600.00"))
        self.assertEqual(created_q.remaining_balance, Decimal("151600.00"))
        self.assertEqual(created_q.subsidy_estimate_amount, Decimal("78000.00"))
