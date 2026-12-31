# Website Feature Inventory — SOLAR HEIGHTS

> **Generated:** 30 December 2026 | **Business Type:** Solar Dealership | **Source:** Live Django inspection (zero invented features)

## Summary Counts
- **Total Django Models:** 36
- **Total URL Routes (excluding `/django-admin/`):** 112
- **Total Forms:** 37
- **Total Form Fields:** 363

## 1. Modular Django Apps & Database Models

| # | App | Model | Fields Count | Key Fields |
| --- | --- | --- | --- | --- |
| 1 | `accounts` | `User` | 17 | `id, password, last_login, is_superuser, username, first_name, last_name, email (+9 more)` |
| 2 | `accounts` | `ActivityLog` | 9 | `id, user, action, module, object_type, object_id, description, ip_address (+1 more)` |
| 3 | `core` | `BusinessType` | 9 | `id, name, slug, description, is_custom, is_active, display_order, created_at (+1 more)` |
| 4 | `core` | `BusinessSettings` | 48 | `id, business_name, tagline, primary_business_type, short_description, about_intro, mission, vision (+40 more)` |
| 5 | `core` | `WebsiteModule` | 8 | `id, key, label, description, is_enabled, show_in_nav, display_order, updated_at` |
| 6 | `core` | `HomepageSection` | 13 | `id, section_key, title, subtitle, content, cta_text, cta_url, secondary_cta_text (+5 more)` |
| 7 | `core` | `NavigationItem` | 8 | `id, label, url, location, module_key, open_in_new_tab, is_visible, display_order` |
| 8 | `core` | `SubsidyContent` | 29 | `id, heading, scheme_name, scheme_status, subtitle, overview, scheme_details, eligibility_criteria (+21 more)` |
| 9 | `core` | `SubsidyAuditLog` | 6 | `id, actor, action, summary, changes_json, created_at` |
| 10 | `core` | `GovernmentResource` | 12 | `id, title, organization_name, url, description, resource_type, is_verified, last_verified_date (+4 more)` |
| 11 | `core` | `WebsiteSEOSettings` | 10 | `id, default_meta_title, title_suffix, default_meta_description, default_meta_keywords, og_image, canonical_base_url, google_analytics_id (+2 more)` |
| 12 | `core` | `EmailSettings` | 11 | `id, is_enabled, smtp_host, smtp_port, smtp_username, smtp_password, use_tls, use_ssl (+3 more)` |
| 13 | `cms` | `ServiceCategory` | 8 | `id, name, slug, description, display_order, is_active, created_at, updated_at` |
| 14 | `cms` | `Service` | 16 | `id, category, title, slug, icon_class, short_description, description, key_features (+8 more)` |
| 15 | `cms` | `ProductCategory` | 8 | `id, name, slug, description, display_order, is_active, created_at, updated_at` |
| 16 | `cms` | `Product` | 21 | `id, category, name, slug, brand, model_number, short_description, description (+13 more)` |
| 17 | `cms` | `ProductImage` | 7 | `id, product, image, alt_text, is_primary, display_order, created_at` |
| 18 | `cms` | `Project` | 14 | `id, title, slug, location, system_capacity_kw, project_category, installation_type, description (+6 more)` |
| 19 | `cms` | `ProjectImage` | 7 | `id, project, image, caption, is_primary, display_order, created_at` |
| 20 | `cms` | `Testimonial` | 11 | `id, customer_name, location, customer_type, rating, message, is_approved, is_featured (+3 more)` |
| 21 | `cms` | `FAQ` | 8 | `id, question, answer, category, is_published, display_order, created_at, updated_at` |
| 22 | `leads` | `LeadSequence` | 4 | `id, prefix, year, last_number` |
| 23 | `leads` | `ContactEnquiry` | 8 | `id, customer_name, phone, email, subject, message, source_page, created_at` |
| 24 | `leads` | `Lead` | 28 | `id, lead_code, customer_name, phone, email, address, city, customer_category (+20 more)` |
| 25 | `leads` | `LeadNote` | 5 | `id, lead, author, note, created_at` |
| 26 | `leads` | `LeadActivity` | 6 | `id, lead, actor, action, description, created_at` |
| 27 | `leads` | `FollowUp` | 9 | `id, lead, assigned_to, due_date, due_time, remarks, is_completed, completed_at (+1 more)` |
| 28 | `calculator` | `SolarCalculatorSettings` | 20 | `id, avg_daily_generation_per_kw, days_per_month, estimated_cost_per_kw_residential, estimated_cost_per_kw_commercial, estimated_cost_per_kw_industrial, off_grid_cost_multiplier, hybrid_cost_multiplier (+12 more)` |
| 29 | `quotations` | `QuotationTemplate` | 17 | `id, prefix, include_year, number_padding, default_validity_days, default_gst_rate, default_tax_mode, signature_image (+9 more)` |
| 30 | `quotations` | `QuotationSequence` | 4 | `id, prefix, year, last_number` |
| 31 | `quotations` | `Quotation` | 73 | `id, quotation_number, revision_number, lead, status, tax_mode, customer_name, phone (+65 more)` |
| 32 | `quotations` | `QuotationItem` | 20 | `id, quotation, product, service, item_name, category, brand, model_number (+12 more)` |
| 33 | `quotations` | `QuotationTax` | 6 | `id, quotation, tax_name, rate, taxable_amount, tax_amount` |
| 34 | `quotations` | `QuotationPayment` | 9 | `id, quotation, amount, payment_date, method, reference, notes, recorded_by (+1 more)` |
| 35 | `quotations` | `QuotationActivityLog` | 7 | `id, quotation, actor, action, description, revision_number, created_at` |
| 36 | `quotations` | `SalesOrder` | 17 | `id, order_number, quotation, customer_name, phone, email, address, system_capacity_kw (+9 more)` |

## 2. Complete URL Route Inventory (All Implemented Endpoints)

| # | URL Pattern | Route Name | View | Access Area |
| --- | --- | --- | --- | --- |
| 1 | `/sitemap.xml` | `django.contrib.sitemaps.views.sitemap` | `django.contrib.sitemaps.views.sitemap` | Public Website |
| 2 | `/accounts/login/` | `login` | `apps.accounts.views.view` | Auth / Accounts |
| 3 | `/accounts/logout/` | `logout` | `apps.accounts.views.logout_view` | Auth / Accounts |
| 4 | `/accounts/profile/` | `profile` | `apps.accounts.views.profile_view` | Auth / Accounts |
| 5 | `/accounts/users/` | `user_list` | `apps.accounts.views.user_list_view` | Auth / Accounts |
| 6 | `/accounts/users/add/` | `user_create` | `apps.accounts.views.user_create_view` | Auth / Accounts |
| 7 | `/accounts/users/<int:pk>/edit/` | `user_edit` | `apps.accounts.views.user_edit_view` | Auth / Accounts |
| 8 | `/accounts/activity-logs/` | `activity_logs` | `apps.accounts.views.activity_log_list_view` | Auth / Accounts |
| 9 | `/dashboard/` | `home` | `apps.core.dashboard_views.dashboard_home` | Dashboard (RBAC) |
| 10 | `/dashboard/settings/business/` | `business_settings` | `apps.core.dashboard_views.business_settings_view` | Dashboard (RBAC) |
| 11 | `/dashboard/settings/branding/` | `branding_settings` | `apps.core.dashboard_views.branding_settings_view` | Dashboard (RBAC) |
| 12 | `/dashboard/settings/business-types/` | `business_type_list` | `apps.core.dashboard_views.business_type_list_view` | Dashboard (RBAC) |
| 13 | `/dashboard/settings/business-types/add/` | `business_type_create` | `apps.core.dashboard_views.business_type_create_view` | Dashboard (RBAC) |
| 14 | `/dashboard/settings/business-types/<int:pk>/edit/` | `business_type_edit` | `apps.core.dashboard_views.business_type_edit_view` | Dashboard (RBAC) |
| 15 | `/dashboard/settings/business-types/<int:pk>/delete/` | `business_type_delete` | `apps.core.dashboard_views.business_type_delete_view` | Dashboard (RBAC) |
| 16 | `/dashboard/settings/modules/` | `module_list` | `apps.core.dashboard_views.module_list_view` | Dashboard (RBAC) |
| 17 | `/dashboard/settings/modules/<int:pk>/toggle/` | `module_toggle` | `apps.core.dashboard_views.module_toggle_view` | Dashboard (RBAC) |
| 18 | `/dashboard/settings/modules/<int:pk>/edit/` | `module_edit` | `apps.core.dashboard_views.module_edit_view` | Dashboard (RBAC) |
| 19 | `/dashboard/settings/homepage/` | `homepage_sections` | `apps.core.dashboard_views.homepage_section_list_view` | Dashboard (RBAC) |
| 20 | `/dashboard/settings/homepage/<int:pk>/edit/` | `homepage_section_edit` | `apps.core.dashboard_views.homepage_section_edit_view` | Dashboard (RBAC) |
| 21 | `/dashboard/settings/navigation/` | `navigation_list` | `apps.core.dashboard_views.navigation_list_view` | Dashboard (RBAC) |
| 22 | `/dashboard/settings/navigation/add/` | `navigation_create` | `apps.core.dashboard_views.navigation_create_view` | Dashboard (RBAC) |
| 23 | `/dashboard/settings/navigation/<int:pk>/edit/` | `navigation_edit` | `apps.core.dashboard_views.navigation_edit_view` | Dashboard (RBAC) |
| 24 | `/dashboard/settings/navigation/<int:pk>/delete/` | `navigation_delete` | `apps.core.dashboard_views.navigation_delete_view` | Dashboard (RBAC) |
| 25 | `/dashboard/settings/subsidy/` | `subsidy_settings` | `apps.core.dashboard_views.subsidy_settings_view` | Dashboard (RBAC) |
| 26 | `/dashboard/settings/government-resources/` | `gov_resource_list` | `apps.core.dashboard_views.government_resource_list_view` | Dashboard (RBAC) |
| 27 | `/dashboard/settings/government-resources/add/` | `gov_resource_create` | `apps.core.dashboard_views.government_resource_create_view` | Dashboard (RBAC) |
| 28 | `/dashboard/settings/government-resources/<int:pk>/edit/` | `gov_resource_edit` | `apps.core.dashboard_views.government_resource_edit_view` | Dashboard (RBAC) |
| 29 | `/dashboard/settings/government-resources/<int:pk>/toggle/` | `gov_resource_toggle` | `apps.core.dashboard_views.government_resource_toggle_view` | Dashboard (RBAC) |
| 30 | `/dashboard/settings/government-resources/<int:pk>/delete/` | `gov_resource_delete` | `apps.core.dashboard_views.government_resource_delete_view` | Dashboard (RBAC) |
| 31 | `/dashboard/settings/seo/` | `seo_settings` | `apps.core.dashboard_views.seo_settings_view` | Dashboard (RBAC) |
| 32 | `/dashboard/settings/email/` | `email_settings` | `apps.core.dashboard_views.email_settings_view` | Dashboard (RBAC) |
| 33 | `/dashboard/help/` | `help_staff` | `apps.core.dashboard_views.help_staff_view` | Dashboard (RBAC) |
| 34 | `/dashboard/help/admin/` | `help_admin` | `apps.core.dashboard_views.help_admin_view` | Dashboard (RBAC) |
| 35 | `/dashboard/help/manual.pdf` | `help_manual_pdf` | `apps.core.dashboard_views.help_manual_pdf_view` | Dashboard (RBAC) |
| 36 | `/dashboard/cms/services/` | `cms_service_list` | `apps.cms.dashboard_views.service_list_view` | Dashboard (RBAC) |
| 37 | `/dashboard/cms/services/add/` | `cms_service_create` | `apps.cms.dashboard_views.service_create_view` | Dashboard (RBAC) |
| 38 | `/dashboard/cms/services/<int:pk>/edit/` | `cms_service_edit` | `apps.cms.dashboard_views.service_edit_view` | Dashboard (RBAC) |
| 39 | `/dashboard/cms/services/<int:pk>/delete/` | `cms_service_delete` | `apps.cms.dashboard_views.service_delete_view` | Dashboard (RBAC) |
| 40 | `/dashboard/cms/service-categories/` | `cms_service_cat_list` | `apps.cms.dashboard_views.service_category_list_view` | Dashboard (RBAC) |
| 41 | `/dashboard/cms/service-categories/add/` | `cms_service_cat_create` | `apps.cms.dashboard_views.service_category_create_view` | Dashboard (RBAC) |
| 42 | `/dashboard/cms/service-categories/<int:pk>/edit/` | `cms_service_cat_edit` | `apps.cms.dashboard_views.service_category_edit_view` | Dashboard (RBAC) |
| 43 | `/dashboard/cms/service-categories/<int:pk>/delete/` | `cms_service_cat_delete` | `apps.cms.dashboard_views.service_category_delete_view` | Dashboard (RBAC) |
| 44 | `/dashboard/cms/product-categories/` | `cms_product_cat_list` | `apps.cms.dashboard_views.product_category_list_view` | Dashboard (RBAC) |
| 45 | `/dashboard/cms/product-categories/add/` | `cms_product_cat_create` | `apps.cms.dashboard_views.product_category_create_view` | Dashboard (RBAC) |
| 46 | `/dashboard/cms/product-categories/<int:pk>/edit/` | `cms_product_cat_edit` | `apps.cms.dashboard_views.product_category_edit_view` | Dashboard (RBAC) |
| 47 | `/dashboard/cms/product-categories/<int:pk>/delete/` | `cms_product_cat_delete` | `apps.cms.dashboard_views.product_category_delete_view` | Dashboard (RBAC) |
| 48 | `/dashboard/cms/products/` | `cms_product_list` | `apps.cms.dashboard_views.product_list_view` | Dashboard (RBAC) |
| 49 | `/dashboard/cms/products/add/` | `cms_product_create` | `apps.cms.dashboard_views.product_create_view` | Dashboard (RBAC) |
| 50 | `/dashboard/cms/products/<int:pk>/edit/` | `cms_product_edit` | `apps.cms.dashboard_views.product_edit_view` | Dashboard (RBAC) |
| 51 | `/dashboard/cms/products/<int:pk>/images/` | `cms_product_images` | `apps.cms.dashboard_views.product_images_view` | Dashboard (RBAC) |
| 52 | `/dashboard/cms/products/images/<int:pk>/delete/` | `cms_product_image_delete` | `apps.cms.dashboard_views.product_image_delete_view` | Dashboard (RBAC) |
| 53 | `/dashboard/cms/products/<int:pk>/delete/` | `cms_product_delete` | `apps.cms.dashboard_views.product_delete_view` | Dashboard (RBAC) |
| 54 | `/dashboard/cms/projects/` | `cms_project_list` | `apps.cms.dashboard_views.project_list_view` | Dashboard (RBAC) |
| 55 | `/dashboard/cms/projects/add/` | `cms_project_create` | `apps.cms.dashboard_views.project_create_view` | Dashboard (RBAC) |
| 56 | `/dashboard/cms/projects/<int:pk>/edit/` | `cms_project_edit` | `apps.cms.dashboard_views.project_edit_view` | Dashboard (RBAC) |
| 57 | `/dashboard/cms/projects/<int:pk>/images/` | `cms_project_images` | `apps.cms.dashboard_views.project_images_view` | Dashboard (RBAC) |
| 58 | `/dashboard/cms/projects/images/<int:pk>/delete/` | `cms_project_image_delete` | `apps.cms.dashboard_views.project_image_delete_view` | Dashboard (RBAC) |
| 59 | `/dashboard/cms/projects/<int:pk>/delete/` | `cms_project_delete` | `apps.cms.dashboard_views.project_delete_view` | Dashboard (RBAC) |
| 60 | `/dashboard/cms/testimonials/` | `cms_testimonial_list` | `apps.cms.dashboard_views.testimonial_list_view` | Dashboard (RBAC) |
| 61 | `/dashboard/cms/testimonials/add/` | `cms_testimonial_create` | `apps.cms.dashboard_views.testimonial_create_view` | Dashboard (RBAC) |
| 62 | `/dashboard/cms/testimonials/<int:pk>/edit/` | `cms_testimonial_edit` | `apps.cms.dashboard_views.testimonial_edit_view` | Dashboard (RBAC) |
| 63 | `/dashboard/cms/testimonials/<int:pk>/toggle/` | `cms_testimonial_toggle` | `apps.cms.dashboard_views.testimonial_toggle_approval_view` | Dashboard (RBAC) |
| 64 | `/dashboard/cms/testimonials/<int:pk>/delete/` | `cms_testimonial_delete` | `apps.cms.dashboard_views.testimonial_delete_view` | Dashboard (RBAC) |
| 65 | `/dashboard/cms/faqs/` | `cms_faq_list` | `apps.cms.dashboard_views.faq_list_view` | Dashboard (RBAC) |
| 66 | `/dashboard/cms/faqs/add/` | `cms_faq_create` | `apps.cms.dashboard_views.faq_create_view` | Dashboard (RBAC) |
| 67 | `/dashboard/cms/faqs/<int:pk>/edit/` | `cms_faq_edit` | `apps.cms.dashboard_views.faq_edit_view` | Dashboard (RBAC) |
| 68 | `/dashboard/cms/faqs/<int:pk>/delete/` | `cms_faq_delete` | `apps.cms.dashboard_views.faq_delete_view` | Dashboard (RBAC) |
| 69 | `/dashboard/leads/` | `lead_list` | `apps.leads.dashboard_views.lead_list_view` | Dashboard (RBAC) |
| 70 | `/dashboard/leads/add/` | `lead_create` | `apps.leads.dashboard_views.lead_create_view` | Dashboard (RBAC) |
| 71 | `/dashboard/leads/export/` | `lead_export` | `apps.leads.dashboard_views.lead_export_csv_view` | Dashboard (RBAC) |
| 72 | `/dashboard/leads/enquiries/` | `contact_enquiry_list` | `apps.leads.dashboard_views.contact_enquiry_list_view` | Dashboard (RBAC) |
| 73 | `/dashboard/leads/<int:pk>/` | `lead_detail` | `apps.leads.dashboard_views.lead_detail_view` | Dashboard (RBAC) |
| 74 | `/dashboard/leads/<int:pk>/edit/` | `lead_edit` | `apps.leads.dashboard_views.lead_edit_view` | Dashboard (RBAC) |
| 75 | `/dashboard/leads/<int:pk>/delete/` | `lead_delete` | `apps.leads.dashboard_views.lead_delete_view` | Dashboard (RBAC) |
| 76 | `/dashboard/leads/follow-ups/<int:pk>/complete/` | `followup_complete` | `apps.leads.dashboard_views.followup_complete_view` | Dashboard (RBAC) |
| 77 | `/dashboard/calculator/settings/` | `calculator_settings` | `apps.calculator.dashboard_views.calculator_settings_view` | Dashboard (RBAC) |
| 78 | `/dashboard/quotations/` | `quotation_list` | `apps.quotations.dashboard_views.quotation_list_view` | Dashboard (RBAC) |
| 79 | `/dashboard/quotations/create/` | `quotation_create` | `apps.quotations.dashboard_views.quotation_create_view` | Dashboard (RBAC) |
| 80 | `/dashboard/quotations/template/` | `quotation_template_settings` | `apps.quotations.dashboard_views.quotation_template_settings_view` | Dashboard (RBAC) |
| 81 | `/dashboard/quotations/orders/` | `order_list` | `apps.quotations.dashboard_views.order_list_view` | Dashboard (RBAC) |
| 82 | `/dashboard/quotations/orders/<int:pk>/` | `order_detail` | `apps.quotations.dashboard_views.order_detail_view` | Dashboard (RBAC) |
| 83 | `/dashboard/quotations/<int:pk>/` | `quotation_detail` | `apps.quotations.dashboard_views.quotation_detail_view` | Dashboard (RBAC) |
| 84 | `/dashboard/quotations/<int:pk>/edit/` | `quotation_edit` | `apps.quotations.dashboard_views.quotation_edit_view` | Dashboard (RBAC) |
| 85 | `/dashboard/quotations/<int:pk>/duplicate/` | `quotation_duplicate` | `apps.quotations.dashboard_views.quotation_duplicate_view` | Dashboard (RBAC) |
| 86 | `/dashboard/quotations/<int:pk>/pdf/` | `quotation_pdf` | `apps.quotations.dashboard_views.quotation_pdf_view` | Dashboard (RBAC) |
| 87 | `/dashboard/quotations/<int:pk>/status/<str:new_status>/` | `quotation_status` | `apps.quotations.dashboard_views.quotation_status_view` | Dashboard (RBAC) |
| 88 | `/dashboard/quotations/<int:pk>/email/` | `quotation_email` | `apps.quotations.dashboard_views.quotation_send_email_view` | Dashboard (RBAC) |
| 89 | `/dashboard/quotations/<int:pk>/payment/` | `quotation_add_payment` | `apps.quotations.dashboard_views.quotation_add_payment_view` | Dashboard (RBAC) |
| 90 | `/dashboard/quotations/<int:pk>/convert-order/` | `quotation_convert_order` | `apps.quotations.dashboard_views.quotation_convert_order_view` | Dashboard (RBAC) |
| 91 | `/q/pdf/<str:token>/` | `shared_pdf` | `apps.quotations.views.shared_quotation_pdf_view` | Signed Token PDF |
| 92 | `/calculator/` | `index` | `apps.calculator.views.calculator_view` | Public Website |
| 93 | `/calculator/api/estimate/` | `api_estimate` | `apps.calculator.views.calculator_api_view` | Public Website |
| 94 | `/contact/` | `contact` | `apps.leads.views.contact_view` | Public Website |
| 95 | `/get-a-quote/` | `quote` | `apps.leads.views.quote_view` | Public Website |
| 96 | `/api/whatsapp-enquiry/` | `whatsapp_enquiry_api` | `apps.leads.views.whatsapp_enquiry_api_view` | Public Website |
| 97 | `/services/` | `service_list` | `apps.cms.views.service_list_view` | Public Website |
| 98 | `/services/<slug:slug>/` | `service_detail` | `apps.cms.views.service_detail_view` | Public Website |
| 99 | `/products/` | `product_list` | `apps.cms.views.product_list_view` | Public Website |
| 100 | `/products/<slug:slug>/` | `product_detail` | `apps.cms.views.product_detail_view` | Public Website |
| 101 | `/projects/` | `project_list` | `apps.cms.views.project_list_view` | Public Website |
| 102 | `/projects/<slug:slug>/` | `project_detail` | `apps.cms.views.project_detail_view` | Public Website |
| 103 | `/` | `home` | `apps.core.views.home_view` | Public Website |
| 104 | `/about/` | `about` | `apps.core.views.about_view` | Public Website |
| 105 | `/subsidy/` | `subsidy` | `apps.core.views.subsidy_view` | Public Website |
| 106 | `/testimonials/` | `testimonials` | `apps.core.views.testimonials_view` | Public Website |
| 107 | `/privacy-policy/` | `privacy` | `apps.core.views.legal_page_view` | Public Website |
| 108 | `/terms-and-conditions/` | `terms` | `apps.core.views.legal_page_view` | Public Website |
| 109 | `/disclaimer/` | `disclaimer` | `apps.core.views.legal_page_view` | Public Website |
| 110 | `/help/` | `help_customer` | `apps.core.views.help_customer_view` | Public Website |
| 111 | `/robots.txt` | `robots_txt` | `apps.core.views.robots_txt_view` | Public Website |
| 112 | `/^media/(?P<path>.*)$` | `` | `django.views.static.serve` | Public Website |
