from datetime import timedelta
from decimal import Decimal

from django.core.cache import cache
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.calculator.models import SolarCalculatorSettings
from apps.calculator.services import calculate_solar_estimate
from apps.core.management.commands.seed_defaults import Command as SeedCommand
from apps.core.models import GovernmentResource, SubsidyAuditLog, SubsidyContent
from apps.core.subsidy import calculate_pm_surya_ghar_subsidy
from apps.quotations.models import Quotation, QuotationItem, QuotationSequence
from apps.quotations.pdf import generate_quotation_pdf
from apps.quotations.services import calculate_quotation_totals


class PMSuryaGharSubsidyTestSuite(TestCase):
    @classmethod
    def setUpTestData(cls):
        SeedCommand().handle()
        cls.admin = User.objects.create_user(
            username="sub_admin", email="a@test.com", password="StrongPassword123!", role=User.Role.ADMIN
        )
        cls.content_mgr = User.objects.create_user(
            username="sub_cmgr", email="c@test.com", password="StrongPassword123!", role=User.Role.CONTENT_MANAGER
        )
        cls.sales = User.objects.create_user(
            username="sub_sales", email="s@test.com", password="StrongPassword123!", role=User.Role.SALES_STAFF
        )

    def setUp(self):
        cache.clear()
        self.client = Client()

    def test_slab_calculations_residential_and_ineligible_segments(self):
        cfg = SubsidyContent.get_solo()
        # Exact slabs: 1kW=30k, 1.5kW=45k, 2kW=60k, 2.5kW=69k, 3kW=78k, 5kW=78k, 10kW=78k
        cases = [
            (Decimal("1"), Decimal("30000.00")),
            (Decimal("1.5"), Decimal("45000.00")),
            (Decimal("2"), Decimal("60000.00")),
            (Decimal("2.5"), Decimal("69000.00")),
            (Decimal("3"), Decimal("78000.00")),
            (Decimal("5"), Decimal("78000.00")),
            (Decimal("10"), Decimal("78000.00")),
        ]
        for kw, expected in cases:
            res = calculate_pm_surya_ghar_subsidy(kw, "residential", "on_grid", subsidy_cfg=cfg)
            self.assertTrue(res["is_eligible"], f"Expected eligible for {kw} kW")
            self.assertEqual(res["estimated_amount"], expected, f"Mismatch for {kw} kW")

        # Commercial & industrial strictly get NO PM Surya Ghar CFA
        for cat in ("commercial", "industrial"):
            res = calculate_pm_surya_ghar_subsidy(Decimal("5"), cat, "on_grid", subsidy_cfg=cfg)
            self.assertFalse(res["is_eligible"])
            self.assertEqual(res["estimated_amount"], Decimal("0.00"))
            self.assertIn("No PM Surya Ghar CFA", res["eligibility_reason"])

        # Off-grid ineligible by default
        res_off = calculate_pm_surya_ghar_subsidy(Decimal("3"), "residential", "off_grid", subsidy_cfg=cfg)
        self.assertFalse(res_off["is_eligible"])
        self.assertEqual(res_off["estimated_amount"], Decimal("0.00"))

    def test_calculator_keeps_cost_savings_payback_independent_of_subsidy(self):
        sub_cfg = SubsidyContent.get_solo()
        sub_cfg.show_in_calculator = False
        sub_cfg.save()
        cache.clear()

        calc_cfg = SolarCalculatorSettings.get_solo()
        calc_cfg.show_subsidy_estimate = False
        calc_cfg.save()
        cache.clear()

        without_sub = calculate_solar_estimate(monthly_bill=4000, tariff_per_unit=8, customer_category="residential", system_type="on_grid")
        self.assertFalse(without_sub["subsidy"]["enabled"])

        sub_cfg.show_in_calculator = True
        sub_cfg.save()
        cache.clear()

        with_sub = calculate_solar_estimate(monthly_bill=4000, tariff_per_unit=8, customer_category="residential", system_type="on_grid")
        self.assertTrue(with_sub["subsidy"]["enabled"])
        self.assertGreater(with_sub["subsidy"]["estimated_amount"], 0)
        # Cost, savings, and payback MUST be identical regardless of subsidy display
        self.assertEqual(without_sub["estimated_installation_cost"], with_sub["estimated_installation_cost"])
        self.assertEqual(without_sub["estimated_monthly_savings"], with_sub["estimated_monthly_savings"])
        self.assertEqual(without_sub["estimated_annual_savings"], with_sub["estimated_annual_savings"])
        self.assertEqual(without_sub["payback_years"], with_sub["payback_years"])

        # Calculator HTML renders PM Surya Ghar section and official portal link
        resp = self.client.post(reverse("calculator:index"), {
            "monthly_bill": "4000",
            "tariff_per_unit": "8",
            "customer_category": "residential",
            "system_type": "on_grid",
        })
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "PM Surya Ghar")
        self.assertContains(resp, "https://pmsuryaghar.gov.in")
        self.assertContains(resp, "NOT deducted")

    def test_quotation_financial_independence_and_historical_snapshot(self):
        sub_cfg = SubsidyContent.get_solo()
        sub_cfg.scheme_status = SubsidyContent.SchemeStatus.APPLICATIONS_OPEN
        sub_cfg.is_scheme_verified = True
        sub_cfg.last_verified_date = timezone.localdate()
        sub_cfg.vendor_registered_verified = False
        sub_cfg.save()
        cache.clear()

        q = Quotation.objects.create(
            quotation_number=QuotationSequence.next_number(),
            customer_name="Residential Buyer",
            phone="9876543210",
            customer_category="residential",
            system_type="on_grid",
            system_capacity_kw=Decimal("3.00"),
            quotation_date=timezone.localdate(),
            validity_date=timezone.localdate() + timedelta(days=15),
            advance_payment=Decimal("50000.00"),
            include_pm_surya_ghar=True,
            created_by=self.admin,
        )
        q.apply_business_snapshot()
        q.apply_subsidy_snapshot(subsidy_cfg=sub_cfg)
        q.save()
        QuotationItem.objects.create(
            quotation=q, item_name="3kW Solar Kit", quantity=Decimal("1"),
            unit="Set", unit_price=Decimal("180000.00"), gst_rate=Decimal("12.00"),
        )
        calculate_quotation_totals(q)
        q.refresh_from_db()

        # Grand total = 180000 + 21600 = 201600. Subsidy (78000) MUST NOT be deducted!
        self.assertEqual(q.subsidy_estimate_amount, Decimal("78000.00"))
        self.assertEqual(q.grand_total, Decimal("201600.00"))
        self.assertEqual(q.remaining_balance, Decimal("151600.00"))
        self.assertEqual(q.snapshot_subsidy_scheme_status, "Applications Open")
        self.assertTrue(q.snapshot_subsidy_verified)
        self.assertFalse(q.snapshot_vendor_registered_verified)

        # Now mutate live subsidy settings — historical snapshot MUST remain unchanged!
        sub_cfg.slab_3_kw_max_amount = Decimal("50000.00")
        sub_cfg.max_subsidy_cap = Decimal("50000.00")
        sub_cfg.scheme_status = SubsidyContent.SchemeStatus.TEMPORARILY_PAUSED
        sub_cfg.vendor_registered_verified = True
        sub_cfg.vendor_registration_number = "MP-REG-9999"
        sub_cfg.save()
        cache.clear()

        q.refresh_from_db()
        self.assertEqual(q.subsidy_estimate_amount, Decimal("78000.00"))
        self.assertEqual(q.snapshot_subsidy_scheme_status, "Applications Open")
        self.assertFalse(q.snapshot_vendor_registered_verified)

        # PDF generates cleanly with snapshot details
        pdf_bytes = generate_quotation_pdf(q)
        self.assertTrue(pdf_bytes.startswith(b"%PDF-"))
        self.assertGreater(len(pdf_bytes), 2500)

        # Issuing quotation & editing unrelated field preserves snapshot
        q.status = Quotation.Status.SENT
        q.save()
        self.client.force_login(self.admin)
        item = q.items.first()
        self.client.post(reverse("dashboard:quotation_edit", args=[q.pk]), {
            "tax_mode": q.tax_mode,
            "customer_name": q.customer_name,
            "phone": q.phone,
            "customer_category": q.customer_category,
            "quotation_date": q.quotation_date.isoformat(),
            "validity_date": q.validity_date.isoformat(),
            "system_capacity_kw": "3.00",
            "system_type": "on_grid",
            "additional_discount": "0.00",
            "additional_charges": "0.00",
            "transportation_charges": "0.00",
            "advance_payment": "50000.00",
            "include_pm_surya_ghar": "on",
            "customer_notes": "Updated note only",
            "items-TOTAL_FORMS": "1",
            "items-INITIAL_FORMS": "1",
            "items-MIN_NUM_FORMS": "0",
            "items-MAX_NUM_FORMS": "1000",
            "items-0-id": str(item.pk),
            "items-0-item_name": item.item_name,
            "items-0-quantity": "1.00",
            "items-0-unit": "Set",
            "items-0-unit_price": "180000.00",
            "items-0-discount_type": "flat",
            "items-0-discount_value": "0.00",
            "items-0-gst_rate": "12.00",
            "items-0-display_order": "0",
        })
        q.refresh_from_db()
        self.assertEqual(q.customer_notes, "Updated note only")
        self.assertEqual(q.subsidy_estimate_amount, Decimal("78000.00"))
        self.assertEqual(q.snapshot_subsidy_scheme_status, "Applications Open")

    def test_commercial_quotation_shows_ineligible_zero(self):
        q = Quotation.objects.create(
            quotation_number=QuotationSequence.next_number(),
            customer_name="Shop Owner",
            phone="9876541111",
            customer_category="commercial",
            system_type="on_grid",
            system_capacity_kw=Decimal("10.00"),
            quotation_date=timezone.localdate(),
            validity_date=timezone.localdate() + timedelta(days=15),
            include_pm_surya_ghar=True,
            created_by=self.admin,
        )
        q.apply_subsidy_snapshot()
        q.save()
        self.assertFalse(q.snapshot_subsidy_eligible)
        self.assertEqual(q.subsidy_estimate_amount, Decimal("0.00"))
        pdf_bytes = generate_quotation_pdf(q)
        self.assertTrue(pdf_bytes.startswith(b"%PDF-"))

    def test_admin_controls_validation_rbac_and_audit_log(self):
        url = reverse("dashboard:subsidy_settings")

        # Content manager & sales staff blocked
        self.client.force_login(self.content_mgr)
        self.assertEqual(self.client.get(url).status_code, 403)
        self.client.force_login(self.sales)
        self.assertEqual(self.client.get(url).status_code, 403)

        # Admin rejected when marking vendor verified without registration number
        self.client.force_login(self.admin)
        base_payload = {
            "scheme_name": "PM Surya Ghar: Muft Bijli Yojana",
            "heading": "PM Surya Ghar: Muft Bijli Yojana",
            "scheme_status": "applications_open",
            "show_in_calculator": "on",
            "show_in_quotations": "on",
            "slab_1_kw_amount": "30000.00",
            "slab_2_kw_amount": "60000.00",
            "slab_3_kw_max_amount": "78000.00",
            "max_subsidy_cap": "78000.00",
            "eligible_categories_select": ["residential"],
            "eligible_system_types_select": ["on_grid", "hybrid"],
            "official_portal_label": "PM Surya Ghar Official Portal",
            "official_portal_url": "https://pmsuryaghar.gov.in",
            "is_scheme_verified": "on",
            "last_verified_date": "",
            "vendor_registered_verified": "on",
            "vendor_registration_number": "",
            "disclaimer_text": "Estimate only.",
        }
        bad_resp = self.client.post(url, base_payload)
        self.assertEqual(bad_resp.status_code, 200)
        self.assertContains(bad_resp, "Vendor registration number is required")
        self.assertContains(bad_resp, "Enter the last verified date")

        # Valid update creates SubsidyAuditLog with diff
        base_payload["last_verified_date"] = timezone.localdate().isoformat()
        base_payload["vendor_registration_number"] = "PMSG-MP-2026-01"
        base_payload["slab_3_kw_max_amount"] = "78000.00"
        ok_resp = self.client.post(url, base_payload)
        self.assertEqual(ok_resp.status_code, 302)
        self.assertTrue(SubsidyAuditLog.objects.exists())
        log = SubsidyAuditLog.objects.first()
        self.assertEqual(log.actor, self.admin)
        self.assertIn("vendor_registration_number", log.changes_json)

        # Public subsidy page displays verified status & vendor reg
        pub_resp = self.client.get(reverse("core:subsidy"))
        self.assertContains(pub_resp, "Applications Open")
        self.assertContains(pub_resp, "PMSG-MP-2026-01")

    def test_government_resources_seeded_and_rendered_safely(self):
        expected_urls = [
            "https://pmsuryaghar.gov.in/",
            "https://mnre.gov.in/",
            "https://pib.gov.in/",
            "https://www.myscheme.gov.in/schemes/pmsgmb",
            "https://web.umang.gov.in/",
        ]
        self.assertEqual(GovernmentResource.objects.count(), 5)
        resp = self.client.get(reverse("core:subsidy"))
        self.assertEqual(resp.status_code, 200)
        for url in expected_urls:
            self.assertContains(resp, url)
        self.assertContains(resp, 'target="_blank"')
        self.assertContains(resp, 'rel="noopener noreferrer"')
        self.assertContains(resp, "Never share government portal passwords, OTPs")
        # No invented deep link for vendors — shows factual note instead
        self.assertContains(resp, "No verified direct deep link configured")

    def test_government_resource_admin_crud_validation_and_toggle(self):
        list_url = reverse("dashboard:gov_resource_list")
        create_url = reverse("dashboard:gov_resource_create")

        # Non-admins blocked
        self.client.force_login(self.content_mgr)
        self.assertEqual(self.client.get(list_url).status_code, 403)
        self.client.force_login(self.sales)
        self.assertEqual(self.client.get(list_url).status_code, 403)

        # Admin rejected for non-HTTPS URL and missing verified date
        self.client.force_login(self.admin)
        bad_resp = self.client.post(create_url, {
            "title": "Bad Link",
            "organization_name": "Test Org",
            "url": "http://insecure.gov.in/",
            "resource_type": "vendors",
            "is_verified": "on",
            "last_verified_date": "",
            "is_active": "on",
            "display_order": "10",
        })
        self.assertEqual(bad_resp.status_code, 200)
        self.assertContains(bad_resp, "must start with https://")
        self.assertContains(bad_resp, "Provide the last verified date")

        # Valid vendor link creation + audit log
        ok_resp = self.client.post(create_url, {
            "title": "Official Vendor Directory",
            "organization_name": "PM Surya Ghar Portal",
            "url": "https://pmsuryaghar.gov.in/",
            "resource_type": "vendors",
            "description": "Verified portal for checking vendor listings.",
            "is_verified": "on",
            "last_verified_date": timezone.localdate().isoformat(),
            "is_active": "on",
            "display_order": "6",
        })
        self.assertEqual(ok_resp.status_code, 302)
        item = GovernmentResource.objects.get(title="Official Vendor Directory")
        self.assertTrue(SubsidyAuditLog.objects.filter(summary__icontains="Official Vendor Directory").exists())

        # Toggle disables visibility on public page without deleting
        self.client.post(reverse("dashboard:gov_resource_toggle", args=[item.pk]), follow=True)
        item.refresh_from_db()
        self.assertFalse(item.is_active)
        self.assertNotContains(self.client.get(reverse("core:subsidy")), "Official Vendor Directory")
