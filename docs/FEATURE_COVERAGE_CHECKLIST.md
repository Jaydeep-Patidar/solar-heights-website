# Feature Coverage Checklist — SOLAR HEIGHTS

> **Updated:** 30 December 2026 | **Total Features Mapped:** 42 / 42

| # | Feature | Location / Route | Role Access | Purpose & Actions | Doc Reference | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Home Page (Dynamic Sections & Uncropped Hero) | `/` | Public | Company intro, uncropped hero banner, segments, featured services/products/projects, subsidy, FAQs, CTA | Customer Guide Ch. 1 | Verified (PASS) |
| 2 | About Us | `/about/` | Public | Intro, mission, vision, values, expertise, service coverage | Customer Guide Ch. 2 | Verified (PASS) |
| 3 | Services Catalog & Compact Detail Layout | `/services/, /services/<slug>/` | Public | Category filter, side-by-side 4:3 photo + Overview, 2-col Key Highlights, equal-height CTAs | Customer Guide Ch. 3 | Verified (PASS) |
| 4 | Products Catalog & Interactive Gallery + Lightbox | `/products/, /products/<slug>/` | Public | Search, category filter, clickable thumbnail switcher, Prev/Next, keyboard arrows, Zoom lightbox | Customer Guide Ch. 4 | Verified (PASS) |
| 5 | Projects & Gallery | `/projects/, /projects/<slug>/` | Public | Completed installations, filters, photo gallery, similar-system WhatsApp | Customer Guide Ch. 5 | Verified (PASS) |
| 6 | Solar Savings Calculator (Responsive Cards) | `/calculator/ & API` | Public | Capacity, panels, generation, cost, savings, payback, separate PM Surya Ghar CFA, mobile single-line sizing | Customer Guide Ch. 6 | Verified (PASS) |
| 7 | PM Surya Ghar Subsidy Page | `/subsidy/` | Public | Slabs, scheme status, last verified date, 5 official .gov.in links, OTP notice | Customer Guide Ch. 7 | Verified (PASS) |
| 8 | Quick WhatsApp Enquiry Popup & API | Global modal + `POST /api/whatsapp-enquiry/` | Public | 3 fields (Name *, Mobile *, optional Requirement), auto page URL/title, saves Lead (`SH-YYYY-XXXXX`) before WhatsApp redirect, duplicate guard | Customer Guide Ch. 8 | Verified (PASS) |
| 9 | Testimonials Page | `/testimonials/` | Public | Approval-gated customer feedback only | Customer Guide Ch. 9 | Verified (PASS) |
| 10 | Contact Us & Google Map | `/contact/` | Public | Business info, map embed, WhatsApp popup, contact enquiry form (honeypot + rate limit) | Customer Guide Ch. 10 | Verified (PASS) |
| 11 | Get a Quote Form | `/get-a-quote/` | Public | Dedicated quotation request form, calculator prefill support | Customer Guide Ch. 11 | Verified (PASS) |
| 12 | Formatted Legal Pages (Sticky TOC) | `/privacy-policy/, /terms-and-conditions/, /disclaimer/` | Public | XSS-safe Markdown formatter, Last Updated badge, switcher tabs, sticky TOC, dynamic live business contact substitution | Customer Guide Ch. 12 | Verified (PASS) |
| 13 | Red Required Field Asterisks (`*`) | All public, dashboard & settings forms | All | Consistent red `<span class="text-danger">*</span>` on required fields | All Guides | Verified (PASS) |
| 14 | Sitemap, Robots, Custom 404 | `/sitemap.xml, /robots.txt, 404` | Public | SEO discovery & friendly error pages | Admin Guide Ch. 8 | Verified (PASS) |
| 15 | In-Website Customer Help | `/help/` | Public | Searchable Hinglish customer help & TOC (no internal admin docs exposed) | Customer Guide Ch. 13 | Verified (PASS) |
| 16 | Login / Logout / Profile & Avatar | `/accounts/login/, /logout/, /profile/` | All Roles | Auth, avatar upload & preview, topbar display | Staff Guide Ch. 1 | Verified (PASS) |
| 17 | Dashboard Overview & KPIs | `/dashboard/` | All Staff/Admin | Role-scoped leads, quotes, pipeline value, follow-ups, recent activities | Admin Guide Ch. 1 | Verified (PASS) |
| 18 | Lead Management CRM & Sequential Lead IDs | `/dashboard/leads/` | Sales/Admin/Super | `SH-YYYY-XXXXX` Lead IDs, Source filter (`Website WhatsApp`), Lead ID search, Call/WA buttons, CSV export (formula-safe), duplicate check | Staff/Admin Guide | Verified (PASS) |
| 19 | Lead → Quotation Prefill | `/dashboard/quotations/create/?lead=<id>` | Sales/Admin/Super | Auto-prefills customer details & links quote to lead | Workflow #5 | Verified (PASS) |
| 20 | Quotation Builder & Dynamic Items | `/dashboard/quotations/` | Sales/Admin/Super | Unlimited items, catalog pick, custom items, discounts, GST, tax-exclusive/inclusive, live preview + server Decimal calc | Admin/Staff Guide | Verified (PASS) |
| 21 | PM Surya Ghar Quote Snapshot | `Quotation model & form` | Sales/Admin/Super | Frozen historical snapshot; NEVER deducted from payable total/advance/balance | Admin Guide Ch. 7 | Verified (PASS) |
| 22 | Quotation PDF & URL-Safe Share Token | `/dashboard/quotations/<id>/pdf/, /q/pdf/<token>/` | Sales/Admin/Super + Customer Link | Multi-page A4 ReportLab PDF, colon-free base64url token (legacy compatible), Viewed tracking, Copy/Open buttons, local URL warning | Admin Guide Ch. 7 | Verified (PASS) |
| 23 | WhatsApp Quotation Sharing | `Quotation detail` | Sales/Admin/Super | Prefilled wa.me link with PDF URL on its own line; prefers Canonical Base URL over localhost | Workflow #6 | Verified (PASS) |
| 24 | SMTP Email Quotation Sending | `/dashboard/quotations/<id>/email/` | Sales/Admin/Super | Attaches PDF; sends via configured SMTP or reports honest error & logs attempts | Admin Guide Ch. 7 | Configured (verify on prod) |
| 25 | Quotation Payment History & Validation | `/dashboard/quotations/<id>/, /payment/` | Sales/Admin/Super | Visible Payment History table with Date/Method/Ref/Notes/Recorded By/Total Recorded badge; inline error flash on invalid payment | Admin Guide Ch. 7 | Verified (PASS) |
| 26 | Sales Orders Conversion | `/dashboard/quotations/orders/` | Admin/Super | Duplicate-safe Accepted → Confirmed Order conversion (`ORD-SOL-YYYY-XXXX`) | Workflow #7 | Verified (PASS) |
| 27 | Quotation Template Settings | `/dashboard/quotations/template/` | Admin/Super | Prefix, padding, validity, default GST, signature, payment/warranty/T&C | Admin Guide Ch. 7 | Verified (PASS) |
| 28 | Homepage Sections & Navigation | `/dashboard/settings/homepage/, /navigation/` | Content/Admin/Super | Toggle visibility, reorder, edit CTAs, auto-hide disabled modules | Admin Guide Ch. 3 | Verified (PASS) |
| 29 | Services, Products & Categories CRUD | `/dashboard/cms/services/, /products/` | Content/Admin/Super | Add/edit/delete, multiple product images, specs, warranty | Admin Guide Ch. 3 | Verified (PASS) |
| 30 | Projects & Gallery CRUD | `/dashboard/cms/projects/` | Content/Admin/Super | Add/edit/delete, multi-photo uploads & cover selection | Admin Guide Ch. 3 | Verified (PASS) |
| 31 | Testimonials & FAQs CRUD | `/dashboard/cms/testimonials/, /faqs/` | Content/Admin/Super | Approve/hide testimonials, manage FAQs | Admin Guide Ch. 3 | Verified (PASS) |
| 32 | Calculator Assumptions | `/dashboard/calculator/settings/` | Admin/Super | Editable generation, cost/kW, tariff, efficiency, panel wattage, maintenance % | Admin Guide Ch. 5 | Verified (PASS) |
| 33 | PM Surya Ghar Admin & Audit Log | `/dashboard/settings/subsidy/` | Admin/Super | Slabs, status, last verified date, vendor verification, diff-based SubsidyAuditLog | Admin Guide Ch. 6 | Verified (PASS) |
| 34 | Official Government Resources CRUD | `/dashboard/settings/government-resources/` | Admin/Super | Add/edit/disable/reorder HTTPS .gov.in links | Admin Guide Ch. 6 | Verified (PASS) |
| 35 | SEO Settings & Canonical Base URL | `/dashboard/settings/seo/` | Admin/Super | Meta tags, OG image, canonical URL (also used by WhatsApp quote links), GA ID, robots extras | Admin Guide Ch. 8 | Verified (PASS) |
| 36 | Business Settings & Maps Embed | `/dashboard/settings/business/` | Super Admin | Identity, contact, verified GSTIN, iframe/embed URL extractor + preview, legal pages | Admin Guide Ch. 2 | Verified (PASS) |
| 37 | Branding & Theme Colors | `/dashboard/settings/branding/` | Super Admin | Logo, favicon, hero/about images, live CSS palette colors | Admin Guide Ch. 2 | Verified (PASS) |
| 38 | Business Types & Modules Toggle | `/dashboard/settings/business-types/, /modules/` | Super Admin | 8 built-in + custom business types; non-destructive module disable/enable | Admin Guide Ch. 2 | Verified (PASS) |
| 39 | SMTP Email Settings | `/dashboard/settings/email/` | Super Admin | SMTP credentials, live Send Test Email check, async Quick WA email alerts | Admin Guide Ch. 8 | Configured (verify on prod) |
| 40 | Users, Roles & Activity Logs | `/accounts/users/, /accounts/activity-logs/` | Super Admin | Create/edit staff, assign 4 roles, audit logs | Admin Guide Ch. 9 | Verified (PASS) |
| 41 | Official WhatsApp Webhook Ready Stub | `apps/leads/whatsapp_service.py` | Internal | `whatsapp_external_id` field + `parse_official_whatsapp_webhook()` stub (raises NotImplementedError) | Admin Guide Ch. 4 | Ready (future integration) |
| 42 | In-Website Staff/Admin Help & PDF | `/dashboard/help/, /help/admin/, /help/manual.pdf` | RBAC Protected | Updated Staff guide, Admin-only guide, protected PDF manual download | All Guides | Verified (PASS) |
