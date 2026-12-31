# Admin & Super Admin Complete User Guide — SOLAR HEIGHTS (Simple Hinglish)

Yeh guide **Admin** aur **Super Admin** roles ke liye hai. Sabhi controls `/dashboard/` ke andar role-based permissions (RBAC) ke saath protected hain.

---

## Chapter 1: Dashboard Overview (`/dashboard/`)
- **Summary KPI Cards:** Total Leads, New, Contacted, Qualified, Converted, Total Quotations, Draft/Sent/Accepted Quotes aur Total Quote Pipeline Value (₹).
- **Tables:** Recent Leads, Upcoming & Overdue Follow-Ups (red highlight = overdue), Recent Quotations, aur Recent Activity Logs (Admin/Super Admin).
- **Active Menu Highlighting:** Left sidebar me current selected module (aur uske Add/Edit/Detail pages) automatically highlight hota hai.
- **Mobile Sidebar:** `< 992px` screen par hamburger toggle se sidebar khulta hai; `×` close button, backdrop click ya `Escape` key se band hota hai aur background scroll lock rehta hai.
- **Required Field Indicators:** Sabhi public, dashboard aur settings forms me mandatory fields par laal star (`*`) dikhta hai.

## Chapter 2: Business Settings, Branding, Types, Modules & Legal Pages *(Super Admin)*
### Business Settings (`/dashboard/settings/business/`)
- Edit karein: Business Name, Tagline, Primary Business Type, Enabled Business Types, About/Mission/Vision/Values/Expertise, Service Coverage, Phone, Alternate Phone, WhatsApp, Email, Address, City/State/Country/Pincode, Business Hours, Website URL.
- **Google Maps Embed URL:** Plain `https://www.google.com/maps/embed?...` URL **ya** poora `<iframe src="...">` snippet paste kar sakte hain — system automatically `src` nikal leta hai aur neeche live **Map Embed Preview** dikhata hai. Regular share links reject kiye jate hain.
- **GSTIN:** Sirf tab enter karein jab registered aur verified ho, aur **GSTIN Verified** switch ON hone par hi website aur Quotation PDF par dikhega.
- **Legal Pages (Privacy Policy, Terms & Conditions, Disclaimer):** Markdown (`#`, `###`, `**bold**`, `- list`) likhne par public pages automatically XSS-safe styled HTML, **Last Updated** badge, switcher tabs, aur desktop **sticky `On This Page` Table of Contents** me render hote hain. `[Your Business Email]`, `[Your Business Phone Number]`, `[Your Business Address]` aur `[Your Website URL]` placeholders live Business Settings se dynamically replace hote hain.
- **Validation Summary:** Agar koi field galat ho to form ke top par red error banner exact field naam ke saath dikhta hai.

### Branding & Theme Colors (`/dashboard/settings/branding/`)
- Upload karein: **Logo**, **Favicon**, **Hero Banner Image** (homepage par uncropped `object-fit: contain`), **About Us Image** (max 5 MB; current thumbnail preview visible).
- Color pickers: Primary, Secondary, Accent, Text aur Background colors — save karte hi poori public website, Quick WhatsApp modal aur dashboard theme instantly update hoti hai.

### Business Types (`/dashboard/settings/business-types/`)
- Built-in 8 types + unlimited **Custom Business Types** add/edit/delete kar sakte hain. Primary type `Business Settings` se switch hota hai — koi code rewrite ya data loss nahi hota.

### Website Modules (`/dashboard/settings/modules/`)
- Har module (`services`, `products`, `projects`, `calculator`, `subsidy`, `testimonials`, `faqs`, `quote`, `contact`, `leads`, `quotations`, `orders`) ko **Enable / Disable** karein ya label edit karein.
- **Non-destructive rule:** Module Disable karne se uske public pages, nav links aur homepage sections hide hote hain, **par database ke records delete nahi hote**. Dobara Enable karte hi wapas aa jate hain.

## Chapter 3: Website Content Management (CMS) *(Content Manager / Admin / Super Admin)*
- **Homepage Sections (`/dashboard/settings/homepage/`):** Sabhi 12 homepage sections ka title, subtitle, content (`Title | Description` lines for Why Choose Us / Benefits), CTA text/URL, related module key, visibility toggle aur display order edit karein.
- **Navigation Menu (`/dashboard/settings/navigation/`):** Header & Footer links add/edit/delete/reorder karein. Optional `module_key` set karne se disabled module ka link automatically hide hota hai.
- **Services (`/dashboard/cms/services/` & Categories):** Add/edit/delete/publish/feature/reorder. Valid Bootstrap Icons class use karein (e.g., `bi-house-check`, `bi-building`, `bi-tools`). Detail page par image compact `4:3` card me Service Overview ke side-by-side aur Key Highlights 2-column checkmark grid me render hota hai.
- **Products (`/dashboard/cms/products/` & Categories):** Add/edit/delete products (specs as `Key: Value` per line, warranty, optional indicative price, unit, default GST rate, availability). **Images (`Images (N)`):** Multiple images upload karein aur ek ko `Primary` set karein — public detail page par interactive thumbnail switcher, Prev/Next arrows, keyboard navigation aur Zoom lightbox automatic chalta hai.
- **Projects & Gallery (`/dashboard/cms/projects/`):** Add/edit/delete completed projects. **Photos:** Multiple photos upload karein aur Cover select karein.
- **Testimonials (`/dashboard/cms/testimonials/`):** Add/edit/delete; **Approve / Hide** toggle se control karein. Unapproved testimonials public website par kabhi nahi dikhte.
- **FAQs (`/dashboard/cms/faqs/`):** Question, answer, category, order aur publish toggle.

## Chapter 4: Lead CRM & Quick WhatsApp Enquiry Tracking (`/dashboard/leads/`)
- Public **Contact** (`/contact/`), **Get a Quote** (`/get-a-quote/`), aur **Quick WhatsApp Enquiry** popup (`POST /api/whatsapp-enquiry/`) sabhi enquiries existing `Lead` model me unique sequential **`SH-YYYY-XXXXX`** Lead ID (`LeadSequence`) ke saath save hoti hain.
- **Quick WhatsApp Enquiry Details:**
  - Compact 3-field popup (`Customer Name *`, `Mobile Number *`, optional `Requirement` with 8 options).
  - Auto-captures `source_page_url` & `source_page_title` (saved in `Lead.source_page_url`, `Lead.message` metadata & `LeadActivity`).
  - Sets `enquiry_source = Website WhatsApp`, `status = New`, Indian 10-digit phone normalization, honeypot, rate limiting, and duplicate prevention (`submission_token` + 2-min phone+requirement guard).
  - Save hone ke **baad hi** `wa.me` link open hota hai. SMTP configured hone par notification email background thread me bhejta hai taaki modal response instant rahe.
  - Webhook-ready placeholder field `whatsapp_external_id` & stub `parse_official_whatsapp_webhook()` reserved hai (future official Meta Cloud API integration ke liye; `wa.me` click ko delivery/read proof nahi maana jata).
- **CRM Features:** Search (`Lead ID` / name / phone / email / city / message), **Source filter** (`Website WhatsApp`, `Website Quote Form`, `Website Contact Form`, `Solar Calculator`, etc.), status/segment/staff filters, duplicate badge (`Dup?`), **Export CSV** (formula-injection safe, respects status & source filters, includes Lead ID & requirement), **+ Add Lead**, **Archive (soft delete)**, **Call** (`tel:`) button, **WhatsApp** customer link (Lead ID prefilled), notes, follow-ups, activity history, aur **CREATE QUOTATION** button.
- **Contact Enquiries Log (`/dashboard/leads/enquiries/`):** Raw contact form submissions ki alag read-only table (Admin/Super Admin).

## Chapter 5: Solar Calculator Settings (`/dashboard/calculator/settings/`) *(Admin / Super Admin)*
- Editable backend assumptions: Avg. daily generation per kW, Days/month, Cost per kW (Residential / Commercial / Industrial), Off-Grid & Hybrid multipliers, Default electricity tariff, System efficiency %, Default panel wattage (W), Annual maintenance %, Roof area sq. ft./kW, Disclaimer text.

## Chapter 6: PM Surya Ghar Subsidy & Official Links *(Admin / Super Admin)*
### Subsidy Controls (`/dashboard/settings/subsidy/`)
- **Scheme Status:** `Applications Open`, `Temporarily Paused`, `Limited Slots`, `Updates Pending`.
- **Verification Gate:** `Is Scheme Verified` tick karne ke liye **Last Verified Date** aur `https://` **Official Source URL** mandatory hai.
- **Configurable Slabs:** First 1 kW (`₹30,000`), First 2 kW (`₹60,000`), 3 kW & above (`₹78,000`), Hard Max Cap (`₹78,000`).
- **Eligibility & Vendor Registration:** Commercial aur industrial ko default **no PM Surya Ghar CFA**. Registration number ke bina `Vendor Registered Verified` allowed nahi hai.
- **Subsidy Audit Log:** Har change before/after diff (`old → new`) aur actor ke saath record hota hai.

### Official Government Resources (`/dashboard/settings/government-resources/`)
- Add, Edit, Enable/Disable, Reorder ya Delete karein bina code edit kiye (`pmsuryaghar.gov.in`, `mnre.gov.in`, `pib.gov.in`, `myscheme.gov.in/schemes/pmsgmb`, `web.umang.gov.in`). Sirf verified `https://` URLs allowed hain.

## Chapter 7: Quotation Management, Payment History, PDF & Sales Orders
### Quotation Template (`/dashboard/quotations/template/`)
- Prefix (`SOL`), Include Year, Number Padding, Default Validity Days, Default GST %, Default Tax Mode (`Exclusive` / `Inclusive`), Signature Image, Signatory Name/Title, Scope of Work, Payment Terms, Timeline, Warranty, Terms & Conditions, Footer text. Template changes **sirf naye quotations** par lagu hote hain.

### Quotations (`/dashboard/quotations/`)
- **Create & Dynamic Line Items:** Manual ya Lead se **CREATE QUOTATION**. Unlimited line items, catalog pick, custom items, discounts, GST %, live preview + authoritative server Decimal calc.
- **PM Surya Ghar Rule:** Optional separate informational snapshot (`Estimated Subsidy: ₹78,000.00`). **Grand Total, Advance aur Balance bilkul change nahi hote.**
- **Payment History:** Quotation Detail page par *Quotation Items* ke neeche **Payment History** table sabhi recorded `QuotationPayment` rows (Date, Method, Reference, Notes, Recorded By, Amount & Total Recorded badge/footer) dikhati hai. Invalid payment submit karne par top alert banner me exact validation reason dikhta hai.
- **Secure Share Link & WhatsApp Sharing:**
  - Clean **URL-safe base64 signed token** (zero colons `:`) generate hota hai — legacy colon tokens bhi verify hote hain.
  - WhatsApp message me PDF link apni alag line par aata hai.
  - Localhost (`127.0.0.1`) par running ho to **yellow warning banner** dikhta hai; **SEO Settings → Canonical Base URL** (ya live HTTPS domain) set karne par automatically public clickable link use hota hai.
  - One-click **Copy** aur **Open Shared PDF Link** buttons available hain.
- **Other Actions:** `View PDF`, `Download PDF`, `Send PDF Email`, `Edit` (issued quote revise karne par `v2, v3...`), `Duplicate`, `Mark Sent / Accepted / Rejected / Expired`, aur `Convert to Confirmed Order` (sirf Accepted; duplicate-safe).

### Sales Orders (`/dashboard/quotations/orders/`)
- Accepted quote convert hote hi `ORD-SOL-YYYY-XXXX` order banta hai aur linked Lead automatically `Converted` mark hota hai.

## Chapter 8: SEO & SMTP Email Settings
- **SEO Settings (`/dashboard/settings/seo/`):** Default Meta Title, Title Suffix, Meta Description, Keywords, OG Image, **Canonical Base URL** *(live domain set karne par WhatsApp quotation share links yahi public domain use karte hain)*, Google Analytics ID, extra `robots.txt` rules.
- **Email (SMTP) Settings (`/dashboard/settings/email/` — Super Admin):** SMTP Host, Port (`587`/`465`), Username, Password, TLS/SSL, From Email, Admin Notification Email, Enable toggle, aur **Send Test Email** button. *(Live local DB me Gmail SMTP enabled hai; production deploy par fresh credentials verify karein.)*

## Chapter 9: Users, Roles & Activity Logs *(Super Admin)*
- **4 Backend-Enforced Roles:** `Super Admin`, `Admin`, `Content Manager`, `Sales Staff`.
- **Activity Logs (`/accounts/activity-logs/`):** Search & filter by module/action with IP address & timestamp.
