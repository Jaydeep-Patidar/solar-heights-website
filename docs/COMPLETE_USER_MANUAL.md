# Complete Website User Manual — SOLAR HEIGHTS

- **Business Name:** SOLAR HEIGHTS
- **Business Type:** Solar Dealership
- **Location:** Mundla , Badnawar, Dhar
- **Phone / WhatsApp:** 9589368479
- **Version:** v2.0
- **Generated:** 30 December 2026
- **Language:** Simple Hinglish + English technical terms

---


---

# Part 1: Customer User Guide

# Customer User Guide — SOLAR HEIGHTS (Simple Hinglish)

Yeh guide **naye customers** ke liye hai taaki aap bina kisi technical help ke poori website aasani se use kar sakein.

---

## Chapter 1: Home Page (`/`)
- **Kya hai:** Website ka main welcome page.
- **Kya-kya milta hai:**
  - Hero banner (uncropped responsive banner image, company intro, **Get a Quote**, **Solar Calculator** aur **WhatsApp Us** buttons)
  - Customer Segments (**Residential Solar**, **Commercial Solar**, **Industrial Solar**) — har card se seedha us category ka quote request khulta hai.
  - About Intro, Featured Services, Featured Products, Why Choose Us, Completed Projects, Benefits of Going Solar, Government Subsidy Assistance, Customer Testimonials (sirf approved), FAQs aur Contact CTA.
- **Navigation Tips:**
  - Desktop (`>= 1200px`) par sabhi menu links ek row me dikhte hain; current page highlighted rehta hai.
  - Mobile / Tablet (`< 1200px`) par top-right hamburger button press karein. Menu open hone par background page scroll lock rehta hai; **Escape** press karne ya bahar backdrop par click karne se menu band hota hai aur page apni exact purani position par rehta hai.
  - Bottom-right green floating **WhatsApp** icon se kisi bhi page se **Quick WhatsApp Enquiry** popup khulta hai.

## Chapter 2: About Us (`/about/`)
- **Purpose:** Company ka introduction, Mission, Vision, Values, Expertise aur Service Coverage samajhne ke liye.
- **Action:** **Request a Consultation** button aapko Quote form par le jata hai.

## Chapter 3: Services (`/services/` & `/services/<slug>/`)
- **Available Categories:** `Installation`, `System Types`, `Support` (admin configurable).
- **Kaise use karein:**
  1. Top category buttons se filter karein (`All Services`, `Installation`, etc.).
  2. Kisi bhi service par **View Details** click karein — compact `4:3` rooftop photo **Service Overview** ke side-by-side dikhti hai (mobile par cleanly stacked) aur neeche 2-column checkmark **Key Highlights** grid milta hai.
  3. Equal-height buttons se **Get a Quote**, **WhatsApp Enquiry** (auto-selected requirement ke saath Quick popup), ya **Call** use karein.

## Chapter 4: Products Catalog & Interactive Gallery (`/products/`)
- **Categories:** Solar Panels, Solar Inverters, Solar Batteries, Mounting Structures, Solar Cables, Solar Accessories, Other Solar Equipment.
- **Kaise search/filter karein:**
  1. Search box me product name, brand ya model number likhein aur Category filter lagayein.
  2. Detail page (`/products/<slug>/`) par availability, warranty, technical specification table aur price (ya *Request Best Price*) dikhta hai.
  3. **Interactive Image Gallery (Secondary Images):**
     - Neeche kisi bhi thumbnail par click karke main photo badlein (active thumbnail highlight hota hai).
     - Main photo par **Prev / Next** arrows ya keyboard `←` / `→` keys use karein (`1 / 4` counter ke saath).
     - Main photo par click karke full-size **Zoom** lightbox modal kholein (`Escape` se band karein).
  4. **WhatsApp Enquiry** click karne par Quick popup me requirement automatically *Solar Panel* select hoti hai.

## Chapter 5: Projects & Gallery (`/projects/`)
- **Kaise dekhein:** Category filters (`All`, `Residential`, `Commercial`, `Industrial`, `Agricultural`, `Other`) use karein.
- **Project Detail:** Capacity (kW), location, installation type, completion date, multiple site photos aur **Enquire About Similar System** WhatsApp button (category & kW context ke saath).

## Chapter 6: Solar Savings Calculator (`/calculator/`)
- **Purpose:** Apne electricity bill ya unit consumption ke base par indicative solar recommendation nikalna. Sabhi result cards desktop aur mobile (`375px` single-line value sizing) dono par cleanly fit hote hain.
- **Step-by-step:**
  1. **Monthly Electricity Bill (₹)** *ya* **Monthly Consumption (Units/kWh)** dalein (kam se kam ek zaroori hai).
  2. **Electricity Tariff (₹/kWh)** check/update karein (e.g., `7` ya `8`).
  3. **Customer Category** (`Residential`, `Commercial`, `Industrial`) aur **Solar System Type** (`On-Grid`, `Off-Grid`, `Hybrid`) chunein.
  4. Optional Location likhein aur **Calculate Solar Estimate** dabayein.
- **Output:** Recommended Capacity (kW), Approx. Panels count, Est. Monthly Units (kWh), Est. Installation Cost, Est. Monthly Savings, Est. Annual Net Savings, Approx. Payback Period, Shade-Free Roof Area, aur **alag se** PM Surya Ghar Subsidy Estimate (sirf eligible residential ke liye).
- **Important Example:**
  - *Residential, ₹2,000 bill, ₹7/unit, On-Grid:* Recommended `3.0 kW`, `6 panels (540W)`, Cost `₹1,65,000.00`, Payback `7.38 Years`, Separate PM Surya Ghar CFA Estimate `₹78,000.00` (cost/savings se minus nahi hota).
  - *Commercial ₹10,000 / Industrial ₹25,000:* **Not Eligible (`₹0.00`)** for PM Surya Ghar CFA.
- **Next Step:** **Get Official Quotation** button aapka data quote form me auto-fill karta hai, aur **Discuss on WhatsApp** Quick Enquiry popup (*Solar Calculator Enquiry* pre-selected) kholta hai.

## Chapter 7: PM Surya Ghar Subsidy & Official Links (`/subsidy/`)
- **Kya dikhta hai:** Scheme name, current status badge (`Applications Open` / `Temporarily Paused` / `Limited Slots` / `Updates Pending`), **Last Verified Date**, configured residential CFA slabs (`1 kW: ₹30,000 | 2 kW: ₹60,000 | 3 kW & above: max ₹78,000`), eligibility aur documents.
- **Official Government Resources (new tab me open hote hain):**
  1. PM Surya Ghar National Portal (`https://pmsuryaghar.gov.in/`)
  2. MNRE Official Website (`https://mnre.gov.in/`)
  3. PIB Government Announcements (`https://pib.gov.in/`)
  4. MyScheme — PM Surya Ghar (`https://www.myscheme.gov.in/schemes/pmsgmb`)
  5. UMANG (`https://web.umang.gov.in/`)
- **Safety Warning:** Kabhi bhi apna government portal **password, OTP ya login credentials** kisi ko na dein (hamare staff ko bhi nahi). Subsidy approval ya amount ki guarantee website nahi deti.

## Chapter 8: Quick WhatsApp Enquiry Popup
- Website ke **sabhi WhatsApp buttons** (Top bar, Header, Footer, Floating green button, Home, Services, Products, Projects, Calculator, Contact, Quote) ab seedha redirect karne ke bajaye chhota **Quick WhatsApp Enquiry** popup kholte hain.
- **Sirf 3 fields:**
  1. **Customer Name `*`** (Required, laal star)
  2. **Mobile Number `*`** (Required, valid 10-digit Indian mobile number)
  3. **Requirement (Optional)** — `Residential Solar`, `Commercial Solar`, `Industrial Solar`, `Solar Panel`, `Solar Installation`, `Solar Maintenance`, `Solar Calculator Enquiry`, `Other`.
- **Kaise kaam karta hai:** **Continue to WhatsApp** click karte hi pehle enquiry database me unique **Lead ID** (`SH-YYYY-XXXXX`) ke saath save hoti hai; uske baad pre-filled WhatsApp message (Name, Mobile, optional Requirement, Lead ID) ke saath WhatsApp khulta hai. Agar popup blocker auto-open rok de to success box me **Open WhatsApp Now** click karein.

## Chapter 9: Testimonials (`/testimonials/`)
- Sirf admin dwara **approved** kiye gaye genuine customer testimonials hi yahan dikhte hain.

## Chapter 10: Contact Us (`/contact/`)
- Address, clickable Phone (`tel:`), Email (`mailto:`), Business Hours, WhatsApp button (Quick popup), **Google Maps Location** card (plus direct **Open Map** link) aur Contact Enquiry form.
- Required fields laal star (`*`) ke saath mark hote hain: `Full Name *`, `Phone Number *`, `Message *`. Submit karne par green confirmation message aata hai aur enquiry unique Lead ID ke saath CRM me save hoti hai.

## Chapter 11: Get a Quote (`/get-a-quote/`)
- Detailed solar quotation request form. Required (laal `*`): `Full Name *`, `Mobile / WhatsApp Number *`. Optional: Email, City, Category, Interested Service, Monthly Bill, Monthly Usage (Units/kWh), Required Capacity (kW), Address, Message.

## Chapter 12: Legal Pages
- [Privacy Policy](/privacy-policy/), [Terms & Conditions](/terms-and-conditions/), aur [Disclaimer](/disclaimer/) — sabhi pages clean formatted headings, orange bullet lists, **Last Updated** badge, page switcher tabs, sticky **On This Page** Table of Contents (desktop), aur live company contact box ke saath render hote hain.

## Chapter 13: In-Website Help (`/help/`)
- Footer me **Help & User Guide** link par searchable customer help available hai (public help me koi internal admin instructions nahi hote).


## Screenshots

![Figure 1: Public Home Page (Hero, Navigation & Segments)](screenshots/manual_01_home.png)
*Figure 1: Public Home Page (Hero, Navigation & Segments)*

![Figure 2: Solar Services Catalog with Category Filters](screenshots/manual_02_services.png)
*Figure 2: Solar Services Catalog with Category Filters*

![Figure 3: Redesigned Service Detail (Compact 4:3 Photo + Overview + 2-Col Key Highlights)](screenshots/manual_19_service_detail.png)
*Figure 3: Redesigned Service Detail (Compact 4:3 Photo + Overview + 2-Col Key Highlights)*

![Figure 4: Product Detail Interactive Secondary Image Gallery & Zoom Lightbox](screenshots/manual_20_product_gallery.png)
*Figure 4: Product Detail Interactive Secondary Image Gallery & Zoom Lightbox*

![Figure 5: Solar Savings Calculator with 5.0 kW Result & Separate PM Surya Ghar Card](screenshots/manual_03_calculator.png)
*Figure 5: Solar Savings Calculator with 5.0 kW Result & Separate PM Surya Ghar Card*

![Figure 6: PM Surya Ghar Subsidy & Official Government Resources (.gov.in)](screenshots/manual_04_subsidy.png)
*Figure 6: PM Surya Ghar Subsidy & Official Government Resources (.gov.in)*

![Figure 7: Quick WhatsApp Enquiry Popup (3 Fields — Name *, Mobile *, Optional Requirement)](screenshots/manual_17_quick_whatsapp_modal.png)
*Figure 7: Quick WhatsApp Enquiry Popup (3 Fields — Name *, Mobile *, Optional Requirement)*

![Figure 8: Quick WhatsApp Enquiry Saved Confirmation with Unique Lead ID](screenshots/manual_18_quick_whatsapp_success.png)
*Figure 8: Quick WhatsApp Enquiry Saved Confirmation with Unique Lead ID*

![Figure 9: Public Get a Quote Request Form](screenshots/manual_05_quote.png)
*Figure 9: Public Get a Quote Request Form*

![Figure 10: Contact Us Page with Business Details & Location Map Card](screenshots/manual_06_contact.png)
*Figure 10: Contact Us Page with Business Details & Location Map Card*

![Figure 11: Formatted Legal Page (Privacy Policy) with Sticky Table of Contents](screenshots/manual_21_legal_sticky_toc.png)
*Figure 11: Formatted Legal Page (Privacy Policy) with Sticky Table of Contents*

![Figure 12: In-Website Public Customer Help & Searchable Guide (/help/)](screenshots/manual_07_help_customer.png)
*Figure 12: In-Website Public Customer Help & Searchable Guide (/help/)*


---

# Part 2: Staff User Guide

# Staff User Guide — SOLAR HEIGHTS (Simple Hinglish)

Yeh guide **Sales Staff** aur **Content Manager** accounts ke liye hai. Sirf aapke role ke allowed features yahan documented hain.

---

## 1. Staff Login, Profile & Required Fields
1. Browser me `/accounts/login/` open karein.
2. Apna username aur password enter karke **Sign In** click karein.
3. Top-right corner par apna naam click karke **My Profile** kholein — yahan se naam, email, phone, designation aur apna **Profile Avatar** (max 5 MB JPG/PNG/WEBP/GIF/SVG) update kar sakte hain. Avatar turant topbar aur preview card me dikhta hai.
4. Sabhi website & dashboard forms me laal star (`*`) **mandatory (required)** fields ko highlight karta hai.
5. Kaam complete hone ke baad top-right dropdown se **Logout** zaroor click karein.

## 2. Dashboard (`/dashboard/`)
- Sales Staff ko **sirf apne assigned** Leads, Follow-Ups aur Quotations ke KPI cards aur tables dikhte hain.
- Content Manager ko Website CMS links dikhte hain (Leads/Quotes hidden & backend-blocked).

## 3. Sales Staff Daily Tasks
### A. Leads Check, Quick WhatsApp Leads & Follow-Ups (`/dashboard/leads/`)
1. Sidebar me **Leads** click karein (selected link highlighted rahega).
2. Search box se **Lead ID** (`SH-YYYY-XXXXX`), customer naam, phone, city ya message search karein.
3. **Source Filter** dropdown se `Website WhatsApp` select karke sabhi Quick WhatsApp popup enquiries alag dekhein (green badge ke saath).
4. Lead par **Open** click karein — yahan **Lead ID**, **Enquiry Type / Requirement**, **Interested Product / Service**, clickable **Source Page URL**, **Page Title**, aur WhatsApp redirect timestamp dikhta hai. *(Note: `wa.me` link open hona message delivery confirm nahi karta.)*
5. Top actions me **Call** (`tel:`) ya **WhatsApp** (customer ke phone number par Lead ID ke saath prefilled message) button use karein.
6. Right panel **Update Status & Assignment** se status (`New → Contacted → Qualified → Quotation Sent → Negotiation → Converted / Lost`) aur Next Follow-Up date update karein. *(Sales Staff doosre staff ko lead reassign nahi kar sakte.)*
7. **Internal Notes** me call summary likhein aur **Follow-Ups** schedule karke complete hone par **Mark Done** click karein.
8. **CSV** button current selected Status & Source filter respect karta hai aur Lead ID + Source Page + Requirement export karta hai.

### B. Quotation Create, Payment History & Share Link
1. Lead detail page par **CREATE QUOTATION** button dabayein (customer details, phone, email, address, category aur capacity automatically prefill ho jati hain).
2. **Add Line Item** se products/services ya custom items add karein. Qty, Unit Price, Discount (`Flat` ya `Percent`) aur GST % enter karein. Live summary preview automatically update hota hai (final save par server authoritative calculation karta hai).
3. Optional: Eligible residential system ho to **Include PM Surya Ghar Subsidy Information Section** switch ON karein. **Dhyan dein:** Estimated subsidy kabhi Grand Total, Advance ya Balance se minus nahi hota.
4. **Save Quotation** click karein → unique number (e.g., `SOL-2026-0001`) generate hoga.
5. **Payment History:** Quotation Detail page par *Quotation Items* ke neeche **Payment History** table sabhi recorded payments (Date, Method, Reference, Notes, Recorded By, Amount & Total Recorded badge/footer) dikhati hai. Right sidebar se naya payment save karein (`Amount *`, `Payment date *`, `Method *` mandatory); invalid payment par exact error message dikhta hai.
6. **View PDF / Download PDF / Share WhatsApp / Copy Link / Send PDF Email:** Share token ab clean URL-safe format (bina `:`) me generate hota hai aur WhatsApp message me alag line par aata hai. **Note:** Local `127.0.0.1` URLs ko WhatsApp clickable nahi banata — live HTTPS domain par deploy hone (ya Admin dwara Canonical Base URL set karne) ke baad link automatically clickable jayega.
7. **Mark Sent / Accepted / Rejected / Expired**, ya **Convert to Confirmed Order** (sirf Accepted status par).

## 4. Content Manager Daily Tasks
- **Homepage Sections:** Headings, text, CTAs, order aur visibility edit karein.
- **Services & Categories:** Add/edit/delete/publish/feature services. Detail page par image compact `4:3` ratio me Service Overview ke side-by-side aur Key Highlights 2-column checkmark grid me dikhte hain.
- **Products & Categories:** Product add/edit karein → **Images** page par multiple photos upload karein aur ek ko `Primary` set karein. Public page par secondary images interactive thumbnail gallery + Prev/Next + keyboard arrows + Zoom lightbox me dikhti hain.
- **Projects & Gallery:** Completed project add karein → **Photos** page par multiple photos upload karein aur `Cover` set karein.
- **Testimonials:** Add/edit karein; **Approve / Hide** button se control karein (sirf Approved public dikhte hain).
- **FAQs:** Frequently asked questions add/edit/delete karein.

## 5. Restricted Actions (Permissions)
| Action | Sales Staff | Content Manager |
| --- | --- | --- |
| Doosre staff ke Leads / Quotes dekhna | **Blocked (403)** | **Blocked (403)** |
| Lead Archive / Delete | **Blocked (403)** | **Blocked (403)** |
| Sales Orders Management | **Blocked (403)** | **Blocked (403)** |
| CMS (Services/Products/Projects) | **Blocked (403)** | Allowed |
| PM Surya Ghar Slabs & Gov Links | **Blocked (403)** | **Blocked (403)** |
| Business Settings, Branding, SMTP, Users, Activity Logs | **Blocked (403)** | **Blocked (403)** |
| Admin Help Guide (`/dashboard/help/admin/`) | **Blocked (403)** | **Blocked (403)** |

## 6. In-Website Staff Help
- Sidebar me **Help & Manual → Staff User Guide** (`/dashboard/help/`) par quick searchable instructions aur **Download Complete PDF Manual** link milta hai.


## Screenshots

![Figure 13: Staff & Admin Sign-In Page (/accounts/login/)](screenshots/manual_08_login.png)
*Figure 13: Staff & Admin Sign-In Page (/accounts/login/)*

![Figure 14: Management Dashboard Overview with KPI Cards & Sidebar](screenshots/manual_09_dashboard.png)
*Figure 14: Management Dashboard Overview with KPI Cards & Sidebar*

![Figure 15: Lead Management CRM Listing, Filters & Quick Actions](screenshots/manual_10_leads.png)
*Figure 15: Lead Management CRM Listing, Filters & Quick Actions*

![Figure 16: Website WhatsApp Lead Detail with Lead ID, Source Page & Call/WhatsApp Actions](screenshots/manual_22_whatsapp_lead_detail.png)
*Figure 16: Website WhatsApp Lead Detail with Lead ID, Source Page & Call/WhatsApp Actions*


---

# Part 3: Admin & Super Admin Complete Guide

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


## Screenshots

![Figure 17: Quotation Detail (SOL-2026-0002) with Separate PM Surya Ghar Snapshot](screenshots/manual_11_quotation_detail.png)
*Figure 17: Quotation Detail (SOL-2026-0002) with Separate PM Surya Ghar Snapshot*

![Figure 18: Quotation Payment History Table & Record Payment Form (SOL-2026-0004)](screenshots/manual_23_quotation_payments.png)
*Figure 18: Quotation Payment History Table & Record Payment Form (SOL-2026-0004)*

![Figure 19: Confirmed Sales Order (ORD-SOL-2026-0002)](screenshots/manual_12_order_detail.png)
*Figure 19: Confirmed Sales Order (ORD-SOL-2026-0002)*

![Figure 20: PM Surya Ghar Admin Controls, Slabs, Verification & Audit Log](screenshots/manual_13_subsidy_admin.png)
*Figure 20: PM Surya Ghar Admin Controls, Slabs, Verification & Audit Log*

![Figure 21: Official Government Resources Management Table](screenshots/manual_14_gov_links.png)
*Figure 21: Official Government Resources Management Table*

![Figure 22: Dynamic Business Settings & Google Maps Embed Preview](screenshots/manual_15_business_settings.png)
*Figure 22: Dynamic Business Settings & Google Maps Embed Preview*

![Figure 23: Protected Admin Complete Help Guide (/dashboard/help/admin/)](screenshots/manual_16_help_admin.png)
*Figure 23: Protected Admin Complete Help Guide (/dashboard/help/admin/)*


---

# Part 4: Step-by-Step Practical Workflows

# Step-by-Step Practical Workflow Guide — SOLAR HEIGHTS

Har workflow ke exact steps aur expected result neeche diye gaye hain.

---

### Workflow 1: Customer Submits a Quick WhatsApp Enquiry *(NEW)*
1. Customer website ke kisi bhi **WhatsApp** button (Header, Floating, Home, Services, Products, Projects, Calculator, Contact, Quote) par click karta hai.
2. **Quick WhatsApp Enquiry** popup open hota hai (Service/Product/Calculator pages par `Requirement` auto-select hota hai).
3. Customer **Customer Name `*`** aur **Mobile Number `*`** (10-digit Indian mobile) bharta hai; **Requirement** optional hai.
4. **Continue to WhatsApp** click karta hai.
5. **Expected Result:** Enquiry pehle database me `source = Website WhatsApp`, `status = New`, aur unique Lead ID (`SH-YYYY-XXXXX`) ke saath save hoti hai (duplicate submit blocked). Uske baad pre-filled message (`Name`, `Mobile`, optional `Requirement`, `Lead ID`) ke saath `wa.me` khulta hai.

### Workflow 2: Customer Submits a Form Enquiry (Contact / Get a Quote)
1. Customer `/contact/` ya `/get-a-quote/` open karta hai.
2. Required fields (`Full Name *`, `Phone *`, aur contact par `Message *`) bharta hai.
3. Submit click karta hai.
4. **Expected Result:** Green success message dikhta hai; database me `Lead` record (`status = New`, duplicate check `Dup?` flag ke saath) save hota hai; Contact form se `ContactEnquiry` bhi save hota hai.

### Workflow 2: Admin Receives & Reviews an Enquiry
1. Admin `/dashboard/` par login karta hai — `New Leads` KPI aur `Recent Leads` table update hoti hai.
2. Sidebar → **Leads** → customer naam search karke **Open** click karta hai.
3. **Expected Result:** Customer profile, energy bill/units, source aur duplicate alert dikhta hai.

### Workflow 3: Admin Assigns a Lead to Sales Staff
1. Lead detail page → **Update Status & Assignment**.
2. `Assigned To` dropdown se staff select karein, Status `Contacted` ya `Qualified` rakhein → **Update Lead**.
3. **Expected Result:** Activity History me assignment log hota hai; us staff ko apne dashboard me woh lead dikhne lagti hai.

### Workflow 4: Staff Follows Up with a Customer
1. Sales Staff apni assigned Lead kholta hai → **WhatsApp** ya phone se contact karta hai.
2. **Internal Notes** me call summary save karta hai.
3. **Follow-Ups** me agle follow-up ki date & remarks schedule karta hai → call complete hone par **Mark Done** click karta hai.
4. **Expected Result:** Follow-up dashboard widget & activity log me update hota hai.

### Workflow 5: Create a Quotation Directly from a Lead (Prefill)
1. Lead detail page par **CREATE QUOTATION** button click karein (`/dashboard/quotations/create/?lead=<id>`).
2. Confirm karein customer name, phone, email, address, city, category, monthly bill, usage aur kW auto-filled hain.
3. **Add Line Item** se solar kit/components/custom items add karein, Qty/Price/Discount/GST bharein, optional PM Surya Ghar switch set karein.
4. **Save Quotation** click karein.
5. **Expected Result:** Unique sequential number (`SOL-YYYY-XXXX`), server-calculated Decimal totals aur immutable snapshot save hota hai.

### Workflow 6: Generate Quotation PDF, Record Payment & Share via WhatsApp / Email
1. Quotation detail page par **View PDF** (inline) ya **Download PDF** click karein.
2. Right sidebar **Record Payment** se advance/installment save karein (`Amount *`, `Payment date *`, `Method *`). Saved payments *Quotation Items* ke neeche **Payment History** table me total ke saath turant dikhte hain.
3. **Share WhatsApp** click karein → URL-safe clean signed PDF URL (no `:`) alag line par prefill hota hai. **Copy** ya **Open Shared PDF Link** se direct test karein *(live clickable WhatsApp link ke liye production domain ya SEO Canonical Base URL zaroori hai)*.
4. *(If SMTP configured)* Customer email verify karke **Send PDF Email** click karein.
5. **Expected Result:** Payment logged & Balance recalculated, PDF download/preview succeeds, WhatsApp opens cleanly, aur Email send result log hota hai.

### Workflow 7: Convert Accepted Quotation to Sales Order
1. Quotation detail page → **Mark Accepted** click karein.
2. **Convert to Confirmed Order** button click karein.
3. **Expected Result:** Unique `ORD-SOL-YYYY-XXXX` Sales Order banta hai, linked Lead `Converted` mark hota hai, aur dobara click karne par duplicate order nahi banta.

### Workflow 8: Admin Adds a New Service
1. Sidebar → **Services** → **+ Add Service**.
2. Category, Title, Bootstrap icon class (e.g., `bi-sun`), descriptions, highlights, optional image, `Is published` set karein → **Save Changes**.
3. **Expected Result:** Public `/services/` par turant dikhne lagta hai.

### Workflow 9: Admin Adds a New Product with Multiple Images
1. Sidebar → **Products** → **+ Add Product** → details, specs (`Key: Value` per line), warranty, optional price save karein.
2. Auto-redirect hone par **Images** page par multiple product photos upload karein aur ek ko `Primary` check karein.
3. **Expected Result:** `/products/` aur detail page par gallery & specifications live dikhte hain.

### Workflow 10: Admin Uploads a Completed Project
1. Sidebar → **Projects & Gallery** → **+ Add Project** (location, capacity kW, category, installation type, completion date).
2. **Photos** page par completed site photographs upload karein aur ek ko `Cover` mark karein.
3. **Expected Result:** Public `/projects/` gallery me project card aur photos live dikhte hain.

### Workflow 11: Admin Updates Business Info, Logo, Theme Colors & Map
1. **Business Settings** (`/dashboard/settings/business/`): Name, phone, WhatsApp, email, address, Google Maps embed URL / `<iframe>` save karein (live map preview verify karein).
2. **Branding & Colors** (`/dashboard/settings/branding/`): Logo, favicon, hero/about images aur color palette save karein.
3. **Expected Result:** Public site, navbar, footer, dashboard theme aur **naye** quotation PDFs update ho jate hain (purane issued quotations apna purana snapshot safe rakhte hain).

### Workflow 12: Admin Updates PM Surya Ghar Subsidy & Official Links
1. **PM Surya Ghar Subsidy** (`/dashboard/settings/subsidy/`): Slabs, status, `Last Verified Date`, `Is Scheme Verified`, vendor registration (sirf verified hone par) update karke save karein.
2. **Government Links** (`/dashboard/settings/government-resources/`): Official `https://` URLs add/edit/disable/reorder karein.
3. **Expected Result:** Changes `Subsidy Audit Log` me old/new diff ke saath log hote hain aur `/subsidy/` & `/calculator/` update hote hain.

### Workflow 13: Admin Changes Solar Calculator Assumptions
1. Sidebar → **Calculator Settings** (`/dashboard/calculator/settings/`).
2. Generation/kW, Cost/kW, Tariff, Efficiency %, Panel Wattage ya Maintenance % update karke save karein.
3. **Expected Result:** Public `/calculator/` turant naye backend assumptions se calculation karta hai.

### Workflow 14: Admin Creates & Manages Staff Accounts
1. Sidebar → **Users & Roles** → **+ Add User**.
2. Username, name, email, phone, designation, password aur exact least-privilege role (`Sales Staff` / `Content Manager` / `Admin` / `Super Admin`) set karein → **Save User**.
3. **Expected Result:** Staff login karke sirf apne role ke allowed pages access kar sakta hai.

### Workflow 15: Disable / Re-enable Website Module Safely
1. Sidebar → **Modules** (`/dashboard/settings/modules/`).
2. Kisi module (e.g., `Projects`) par **Disable** click karein.
3. **Expected Result:** Public page `404` aur nav/homepage links hide ho jate hain; database records safe rehte hain. **Enable** karte hi sab wapas live ho jata hai.


---

# Part 5: Complete Form Field Reference (All 37 Forms / 363 Fields)

# Complete Form Field Reference — SOLAR HEIGHTS

> **Generated:** 30 December 2026 | **Total Forms Documented:** 37 | **Total Fields Documented:** 363

Har implemented form aur uske har field ki detail neeche di gayi hai (Simple Hinglish + exact English labels).

### Common Upload & Input Rules
- **Image Uploads (Logo, Favicon, Hero, About, Services, Products, Projects, Avatar, Signature):** JPG, JPEG, PNG, WEBP, GIF ya SVG | Max size: **5 MB**.
- **Date Format:** `YYYY-MM-DD` (browser date picker available).
- **Phone / WhatsApp:** `7–15` digits (10-digit Indian numbers auto-format to `91XXXXXXXXXX` for WhatsApp).
- **Security:** Sabhi forms me CSRF protection active hai; public forms par hidden honeypot (`website`) + rate limit active hai.

## 1. `LoginForm` (`apps.accounts.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Username (`username`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Password (`password`) | Required | Password | - | Standard Django validation. | `Sample value` |

## 2. `ProfileForm` (`apps.accounts.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| First name (`first_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Last name (`last_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Email address (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Phone (`phone`) | Optional | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Designation (`designation`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Avatar (`avatar`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |

## 3. `UserCreateForm` (`apps.accounts.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Username (`username`) | Required | Text | - | Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only. | `Sample value` |
| First name (`first_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Last name (`last_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Email address (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Phone (`phone`) | Optional | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Designation (`designation`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Role (`role`) | Required | Dropdown | Default: `sales_staff` / Options: Super Admin, Admin, Content Manager, Sales Staff | Standard Django validation. | `Sample value` |
| Active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Designates whether this user should be treated as active. Unselect this instead of deletin | `Sample value` |
| Password (`password1`) | Required | Password | - | <ul><li>Your password can’t be too similar to your other personal information.</li><li>You | `Sample value` |
| Password confirmation (`password2`) | Required | Password | - | Enter the same password as before, for verification. | `Sample value` |

## 4. `UserUpdateForm` (`apps.accounts.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Username (`username`) | Required | Text | - | Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only. | `Sample value` |
| First name (`first_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Last name (`last_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Email address (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Phone (`phone`) | Optional | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Designation (`designation`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Role (`role`) | Required | Dropdown | Default: `sales_staff` / Options: Super Admin, Admin, Content Manager, Sales Staff | Standard Django validation. | `Sample value` |
| Active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Designates whether this user should be treated as active. Unselect this instead of deletin | `Sample value` |
| Avatar (`avatar`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| New Password (`new_password`) | Optional | Password | - | Leave blank to keep existing password. | `Sample value` |

## 5. `BrandingSettingsForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Logo (`logo`) | Optional | File / Image Upload | - | Valid image (JPG/PNG/WEBP/GIF/SVG), max 5 MB. | `Sample value` |
| Favicon (`favicon`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Hero image (`hero_image`) | Optional | File / Image Upload | - | Standard Django validation. | `Sample value` |
| About image (`about_image`) | Optional | File / Image Upload | - | Standard Django validation. | `Sample value` |
| Primary color (`primary_color`) | Required | Text | Default: `#0B3D5E` | Standard Django validation. | `#600B30` |
| Secondary color (`secondary_color`) | Required | Text | Default: `#F4B400` | Standard Django validation. | `#D7E41B` |
| Accent color (`accent_color`) | Required | Text | Default: `#1B6B50` | Standard Django validation. | `Sample value` |
| Text color (`text_color`) | Required | Text | Default: `#1F2937` | Standard Django validation. | `Sample value` |
| Background color (`background_color`) | Required | Text | Default: `#FFFFFF` | Standard Django validation. | `Sample value` |

## 6. `BusinessSettingsForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Business name (`business_name`) | Required | Text | Default: `[BUSINESS NAME]` | Standard Django validation. | `SOLAR HIGHTS` |
| Tagline (`tagline`) | Optional | Text | Default: `Reliable Solar Energy Solutions for Home` | Standard Django validation. | `Sample value` |
| Primary business type (`primary_business_type`) | Optional | Dropdown | Options: Solar Dealership, Solar Installation Company, Solar Distributor, Solar Manufacturer, Solar EPC Company, Solar Consultant... | Standard Django validation. | `Sample value` |
| Enabled business types (`enabled_business_types`) | Optional | Multi-Checkbox | Options: Solar Dealership, Solar Installation Company, Solar Distributor, Solar Manufacturer, Solar EPC Company, Solar Consultant... | Standard Django validation. | `Sample value` |
| Short description (`short_description`) | Optional | Multi-line Text | Default: `Providing solar products, consultation, ` | Standard Django validation. | `Sample value` |
| About intro (`about_intro`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Mission (`mission`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Vision (`vision`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Values (`values`) | Optional | Multi-line Text | - | Enter one value per line or short paragraphs. | `Sample value` |
| Expertise (`expertise`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Service coverage (`service_coverage`) | Optional | Text | Default: `Dholana, Barnagar Road & surrounding reg` | Standard Django validation. | `Sample value` |
| Phone number (`phone_number`) | Required | Text | Default: `8959229474` | 7–15 digits; letters rejected. | `8959229474` |
| Alternate phone (`alternate_phone`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Whatsapp number (`whatsapp_number`) | Required | Text | Default: `8959229474` | 7–15 digits; auto-prefixed with 91 if 10 digits. | `8959229474` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Address (`address`) | Required | Multi-line Text | Default: `Dholana, Barnagar Road, Madhya Pradesh, ` | Standard Django validation. | `Sample value` |
| City (`city`) | Required | Text | Default: `Dholana` | Standard Django validation. | `Dholana` |
| State (`state`) | Required | Text | Default: `Madhya Pradesh` | Standard Django validation. | `Madhya Pradesh` |
| Country (`country`) | Required | Text | Default: `India` | Standard Django validation. | `India` |
| Pincode (`pincode`) | Optional | Text | - | Standard Django validation. | `454001` |
| Business hours (`business_hours`) | Required | Text | Default: `Mon - Sat: 9:00 AM - 7:00 PM` | Standard Django validation. | `Sample value` |
| Google Maps Embed Url (`google_maps_embed_url`) | Optional | Text | - | Accepts embed URL or <iframe>; rejects non-embed share links. | `https://www.google.com/maps/embed?pb=...` |
| Website url (`website_url`) | Optional | URL (https://) | - | Will be updated when client domain is active. | `Sample value` |
| Gstin (`gstin`) | Optional | Text | - | Enter only if registered and verified. | `Sample value` |
| Gstin verified (`gstin_verified`) | Optional | Checkbox / Switch | Default: `False` | Only display GSTIN on website/PDF when checked. | `Sample value` |
| Facebook url (`facebook_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Instagram url (`instagram_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Youtube url (`youtube_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Linkedin url (`linkedin_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Twitter url (`twitter_url`) | Optional | URL (https://) | - | Standard Django validation. | `Sample value` |
| Header cta label (`header_cta_label`) | Required | Text | Default: `Get a Quote` | Standard Django validation. | `Sample value` |
| Footer about text (`footer_about_text`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Footer copyright text (`footer_copyright_text`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Whatsapp default message (`whatsapp_default_message`) | Required | Text | Default: `Hello, I would like to enquire about sol` | Standard Django validation. | `Sample value` |
| Floating whatsapp enabled (`floating_whatsapp_enabled`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Privacy policy (`privacy_policy`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Terms and conditions (`terms_and_conditions`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Disclaimer (`disclaimer`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |

## 7. `BusinessTypeForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Name (`name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Is custom (`is_custom`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 8. `EmailSettingsForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Is enabled (`is_enabled`) | Optional | Checkbox / Switch | Default: `False` | Enable only after filling valid SMTP server credentials. | `Sample value` |
| Smtp host (`smtp_host`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Smtp port (`smtp_port`) | Required | Number | Default: `587` | Standard Django validation. | `587` |
| Smtp username (`smtp_username`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Smtp password (`smtp_password`) | Optional | Password | - | Standard Django validation. | `Sample value` |
| Use tls (`use_tls`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Use ssl (`use_ssl`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| From email (`from_email`) | Optional | Email | - | Standard Django validation. | `noreply@yourdomain.com` |
| Admin notification email (`admin_notification_email`) | Optional | Email | - | Receives enquiry alerts when SMTP is enabled. | `owner@yourdomain.com` |

## 9. `GovernmentResourceForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Title (`title`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Organization name (`organization_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Url (`url`) | Required | URL (https://) | - | Must start with https:// for government resources. | `Sample value` |
| Resource type (`resource_type`) | Required | Dropdown | Default: `portal` / Options: Apply for Subsidy, Check Registered Vendors, Scheme Guidelines, Latest Announcements, Official Government Portal, Other Official Resource | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Is verified (`is_verified`) | Optional | Checkbox / Switch | Default: `False` | Check ONLY after verifying the destination URL directly matches the stated official servic | `Sample value` |
| Last verified date (`last_verified_date`) | Optional | Date (YYYY-MM-DD) | - | Required before marking scheme/resource verified. | `Sample value` |
| Is active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 10. `HomepageSectionForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Title (`title`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Subtitle (`subtitle`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Content (`content`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Cta text (`cta_text`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Cta url (`cta_url`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Secondary cta text (`secondary_cta_text`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Secondary cta url (`secondary_cta_url`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Related module key (`related_module_key`) | Optional | Text | - | Hide automatically when this module is disabled. | `Sample value` |
| Is visible (`is_visible`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 11. `NavigationItemForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Label (`label`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Url (`url`) | Required | Text | - | Must start with https:// for government resources. | `Sample value` |
| Location (`location`) | Required | Dropdown | Default: `header` / Options: Header Menu, Footer Quick Links | Standard Django validation. | `Sample value` |
| Module key (`module_key`) | Optional | Text | - | Optional module key; item hides automatically when module is disabled. | `Sample value` |
| Open in new tab (`open_in_new_tab`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is visible (`is_visible`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 12. `SubsidyContentForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Scheme name (`scheme_name`) | Required | Text | Default: `PM Surya Ghar: Muft Bijli Yojana` | Standard Django validation. | `Sample value` |
| Heading (`heading`) | Required | Text | Default: `PM Surya Ghar: Muft Bijli Yojana` | Standard Django validation. | `Sample value` |
| Scheme status (`scheme_status`) | Required | Dropdown | Default: `updates_pending` / Options: Applications Open, Temporarily Paused, Limited Slots, Updates Pending | Never display outdated status as open. Admin must verify before publishing updates. | `Sample value` |
| Subtitle (`subtitle`) | Optional | Text | Default: `Information on applicable government roo` | Standard Django validation. | `Sample value` |
| Show in calculator (`show_in_calculator`) | Optional | Checkbox / Switch | Default: `True` | Display PM Surya Ghar optional subsidy estimate separately in the Solar Calculator. | `Sample value` |
| Show in quotations (`show_in_quotations`) | Optional | Checkbox / Switch | Default: `True` | Allow authorized staff to include optional PM Surya Ghar subsidy info in quotations. | `Sample value` |
| Slab 1 kw amount (`slab_1_kw_amount`) | Required | Number | Default: `30000` | Estimated CFA for first 1 kW (₹). | `30000.00` |
| Slab 2 kw amount (`slab_2_kw_amount`) | Required | Number | Default: `60000` | Total estimated CFA for first 2 kW (₹). | `60000.00` |
| Slab 3 kw max amount (`slab_3_kw_max_amount`) | Required | Number | Default: `78000` | Maximum estimated CFA for 3 kW and above (₹). | `78000.00` |
| Max subsidy cap (`max_subsidy_cap`) | Required | Number | Default: `78000` | Hard maximum cap for residential CFA (₹). | `78000.00` |
| Official portal label (`official_portal_label`) | Optional | Text | Default: `PM Surya Ghar Official Portal` | Standard Django validation. | `Sample value` |
| Official portal url (`official_portal_url`) | Optional | URL (https://) | Default: `https://pmsuryaghar.gov.in` | Must start with https:// when scheme verified. | `https://pmsuryaghar.gov.in/` |
| Is scheme verified (`is_scheme_verified`) | Optional | Checkbox / Switch | Default: `False` | Check ONLY after verifying current scheme status and slabs against official government not | `Sample value` |
| Last verified date (`last_verified_date`) | Optional | Date (YYYY-MM-DD) | - | Required before marking scheme/resource verified. | `Sample value` |
| Vendor registered verified (`vendor_registered_verified`) | Optional | Checkbox / Switch | Default: `False` | Check ONLY after confirming active official PM Surya Ghar vendor registration. | `Sample value` |
| Vendor registration number (`vendor_registration_number`) | Optional | Text | - | Required before marking vendor registration verified. | `Sample value` |
| Vendor registration name (`vendor_registration_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Vendor discom circle (`vendor_discom_circle`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Vendor verified date (`vendor_verified_date`) | Optional | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |
| Overview (`overview`) | Optional | Multi-line Text | Default: `We provide assistance with documentation` | Standard Django validation. | `Sample value` |
| Scheme details (`scheme_details`) | Optional | Multi-line Text | - | Enter ONLY verified scheme details from official government notifications. | `Sample value` |
| Eligibility criteria (`eligibility_criteria`) | Optional | Multi-line Text | Default: `Applicable to eligible residential rooft` | Standard Django validation. | `Sample value` |
| Required documents (`required_documents`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Disclaimer text (`disclaimer_text`) | Required | Multi-line Text | Default: `This subsidy amount is an estimate only,` | Standard Django validation. | `Sample value` |
| Eligible Customer Categories (`eligible_categories_select`) | Optional | Multi-Checkbox | Options: Residential, Commercial (normally NO PM Surya Ghar CFA), Industrial (normally NO PM Surya Ghar CFA), Agricultural | Standard Django validation. | `Sample value` |
| Eligible System Types (`eligible_system_types_select`) | Optional | Multi-Checkbox | Options: On-Grid, Hybrid, Off-Grid | Standard Django validation. | `Sample value` |

## 13. `WebsiteModuleForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Label (`label`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Is enabled (`is_enabled`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Show in nav (`show_in_nav`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 14. `WebsiteSEOSettingsForm` (`apps.core.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Default meta title (`default_meta_title`) | Optional | Text | Default: `Solar Energy Solutions / Dholana, Madhya` | Standard Django validation. | `Sample value` |
| Title suffix (`title_suffix`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Default meta description (`default_meta_description`) | Optional | Multi-line Text | Default: `Solar dealership serving Dholana, Barnag` | Standard Django validation. | `Sample value` |
| Default meta keywords (`default_meta_keywords`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Og image (`og_image`) | Optional | File / Image Upload | - | Standard Django validation. | `Sample value` |
| Canonical base url (`canonical_base_url`) | Optional | URL (https://) | - | Optional canonical domain URL once live. | `Sample value` |
| Google analytics id (`google_analytics_id`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Robots txt extra (`robots_txt_extra`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |

## 15. `FAQForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Question (`question`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Answer (`answer`) | Required | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Category (`category`) | Optional | Text | Default: `General` | Standard Django validation. | `Sample value` |
| Is published (`is_published`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 16. `ProductCategoryForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Name (`name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |
| Is active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |

## 17. `ProductForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Category (`category`) | Optional | Dropdown | Options: Solar Panels, Solar Inverters, Solar Batteries, Mounting Structures, Solar Cables, Solar Accessories... | Standard Django validation. | `Sample value` |
| Name (`name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Brand (`brand`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Model number (`model_number`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Short description (`short_description`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Technical specifications (`technical_specifications`) | Optional | Multi-line Text | - | Enter specifications as 'Key: Value' per line. | `Sample value` |
| Warranty details (`warranty_details`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Price (`price`) | Optional | Number | - | Optional indicative price. Leave blank to show 'Request Price'. | `Sample value` |
| Unit (`unit`) | Optional | Text | Default: `Nos` | Standard Django validation. | `Set` |
| Default gst rate (`default_gst_rate`) | Optional | Number | - | Optional default GST % for quotations. | `Sample value` |
| Availability (`availability`) | Required | Dropdown | Default: `contact_for_availability` / Options: In Stock, Available on Order, Out of Stock, Contact for Availability | Standard Django validation. | `Sample value` |
| Is featured (`is_featured`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is published (`is_published`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |
| Meta title (`meta_title`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Meta description (`meta_description`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 18. `ProductImageForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Image (`image`) | Required | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Alt text (`alt_text`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Is primary (`is_primary`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 19. `ProjectForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Title (`title`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Location (`location`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| System capacity kw (`system_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Project category (`project_category`) | Required | Dropdown | Default: `residential` / Options: Residential, Commercial, Industrial, Agricultural, Other | Standard Django validation. | `Sample value` |
| Installation type (`installation_type`) | Required | Dropdown | Default: `on_grid` / Options: On-Grid, Off-Grid, Hybrid, Rooftop, Ground Mounted, Other | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Completion date (`completion_date`) | Optional | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |
| Is featured (`is_featured`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is published (`is_published`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 20. `ProjectImageForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Image (`image`) | Required | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Caption (`caption`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Is primary (`is_primary`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 21. `ServiceCategoryForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Name (`name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |
| Is active (`is_active`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |

## 22. `ServiceForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Category (`category`) | Optional | Dropdown | Options: Installation, System Types, Support | Standard Django validation. | `Sample value` |
| Title (`title`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Icon class (`icon_class`) | Required | Text | Default: `bi-sun` | Bootstrap Icons class, e.g., bi-sun | `Sample value` |
| Short description (`short_description`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Key features (`key_features`) | Optional | Multi-line Text | - | One feature per line. | `Sample value` |
| Image (`image`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Is featured (`is_featured`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Is published (`is_published`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |
| Meta title (`meta_title`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Meta description (`meta_description`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 23. `TestimonialForm` (`apps.cms.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Location (`location`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Customer type (`customer_type`) | Optional | Text | - | e.g., Residential, Commercial, Industrial | `Sample value` |
| Rating (`rating`) | Required | Dropdown | Default: `5` / Options: 1 Stars, 2 Stars, 3 Stars, 4 Stars, 5 Stars | Standard Django validation. | `Sample value` |
| Message (`message`) | Required | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Is approved (`is_approved`) | Optional | Checkbox / Switch | Default: `False` | Only approved testimonials appear on the public website. | `Sample value` |
| Is featured (`is_featured`) | Optional | Checkbox / Switch | Default: `False` | Standard Django validation. | `Sample value` |
| Display order (`display_order`) | Required | Number | Default: `0` | Standard Django validation. | `Sample value` |

## 24. `FollowUpForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Due date (`due_date`) | Required | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |
| Due time (`due_time`) | Optional | Time (HH:MM) | - | Standard Django validation. | `Sample value` |
| Remarks (`remarks`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Assigned to (`assigned_to`) | Optional | Dropdown | Options: Jaydeep Patidar (Super Admin), Nikhil Patidar (Admin), Manash Patidar (Sales Staff) | Standard Django validation. | `Sample value` |

## 25. `LeadAdminForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Address (`address`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| City (`city`) | Optional | Text | - | Standard Django validation. | `Dholana` |
| Customer category (`customer_category`) | Required | Dropdown | Default: `residential` / Options: Residential, Commercial, Industrial, Agricultural, Other | Standard Django validation. | `Sample value` |
| Enquiry type (`enquiry_type`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Monthly electricity bill (`monthly_electricity_bill`) | Optional | Number | - | Standard Django validation. | `4000` |
| Monthly consumption kwh (`monthly_consumption_kwh`) | Optional | Number | - | Standard Django validation. | `500` |
| Required capacity kw (`required_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Interested service (`interested_service`) | Optional | Dropdown | Options: Residential Solar Installation, Commercial Solar Installation, Industrial Solar Installation, On-Grid Solar Systems, Off-Grid Solar Systems, Hybrid Solar Systems... | Standard Django validation. | `Sample value` |
| Interested product (`interested_product`) | Optional | Dropdown | Options: Waaree 550W Mono PERC Solar Panel (Waaree), 5kW Hybrid Solar Inverter (Growatt), 150Ah Solar Tubular Battery (Luminous), 5kW Hybrid Solar Inverter (Growatt), GI Rooftop Solar Mounting Structure (Generic), 4 Sq.mm Solar DC Cable (Polycab)... | Standard Django validation. | `Sample value` |
| Message (`message`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Enquiry source (`enquiry_source`) | Required | Dropdown | Default: `website_quote` / Options: Website Quote Form, Website Contact Form, Solar Calculator, Website WhatsApp, WhatsApp, Phone Call... | Standard Django validation. | `Sample value` |
| Assigned to (`assigned_to`) | Optional | Dropdown | Options: Jaydeep Patidar (Super Admin), Nikhil Patidar (Admin), Manash Patidar (Sales Staff) | Standard Django validation. | `Sample value` |
| Status (`status`) | Required | Dropdown | Default: `new` / Options: New, Contacted, Qualified, Quotation Sent, Negotiation, Converted... | Standard Django validation. | `Sample value` |
| Next follow up date (`next_follow_up_date`) | Optional | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |

## 26. `LeadNoteForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Note (`note`) | Required | Multi-line Text | - | Standard Django validation. | `Sample value` |

## 27. `LeadStatusUpdateForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Status (`status`) | Required | Dropdown | Default: `new` / Options: New, Contacted, Qualified, Quotation Sent, Negotiation, Converted... | Standard Django validation. | `Sample value` |
| Assigned to (`assigned_to`) | Optional | Dropdown | Options: Jaydeep Patidar (Super Admin), Nikhil Patidar (Admin), Manash Patidar (Sales Staff) | Standard Django validation. | `Sample value` |
| Next follow up date (`next_follow_up_date`) | Optional | Date (YYYY-MM-DD) | - | Standard Django validation. | `Sample value` |

## 28. `PublicContactForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Subject (`subject`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Message (`message`) | Required | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Website (`website`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 29. `PublicQuoteForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| City (`city`) | Optional | Text | - | Standard Django validation. | `Dholana` |
| Address (`address`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Customer category (`customer_category`) | Required | Dropdown | Default: `residential` / Options: Residential, Commercial, Industrial, Agricultural, Other | Standard Django validation. | `Sample value` |
| Monthly electricity bill (`monthly_electricity_bill`) | Optional | Number | - | Standard Django validation. | `4000` |
| Monthly consumption kwh (`monthly_consumption_kwh`) | Optional | Number | - | Standard Django validation. | `500` |
| Required capacity kw (`required_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Interested service (`interested_service`) | Optional | Dropdown | Options: Residential Solar Installation, Commercial Solar Installation, Industrial Solar Installation, On-Grid Solar Systems, Off-Grid Solar Systems, Hybrid Solar Systems... | Standard Django validation. | `Sample value` |
| Message (`message`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Website (`website`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 30. `WhatsAppEnquiryForm` (`apps.leads.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Website (`website`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Customer Name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Requirement (`requirement`) | Optional | Dropdown | Options: -- Select Requirement (Optional) --, Residential Solar, Commercial Solar, Industrial Solar, Solar Panel, Solar Installation... | Standard Django validation. | `Sample value` |
| Interested Service (`interested_service`) | Optional | Dropdown | Options: Residential Solar Installation, Commercial Solar Installation, Industrial Solar Installation, On-Grid Solar Systems, Off-Grid Solar Systems, Hybrid Solar Systems... | Standard Django validation. | `Sample value` |
| Interested Product (`interested_product`) | Optional | Dropdown | Options: Waaree 550W Mono PERC Solar Panel (Waaree), 5kW Hybrid Solar Inverter (Growatt), 150Ah Solar Tubular Battery (Luminous), 5kW Hybrid Solar Inverter (Growatt), GI Rooftop Solar Mounting Structure (Generic), 4 Sq.mm Solar DC Cable (Polycab)... | Standard Django validation. | `Sample value` |
| Required Capacity Kw (`required_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Source Page Url (`source_page_url`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Source Page Title (`source_page_title`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Submission Token (`submission_token`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 31. `SolarCalculatorInputForm` (`apps.calculator.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Monthly Electricity Bill (₹) (`monthly_bill`) | Optional | Number | - | Standard Django validation. | `4000` |
| Monthly Electricity Consumption (Units / kWh) (`monthly_consumption_kwh`) | Optional | Number | - | Standard Django validation. | `500` |
| Electricity Tariff per Unit (₹/kWh) (`tariff_per_unit`) | Optional | Number | - | Standard Django validation. | `8.00` |
| Customer Category (`customer_category`) | Required | Dropdown | Options: Residential, Commercial, Industrial | Standard Django validation. | `Sample value` |
| Solar System Type (`system_type`) | Required | Dropdown | Options: On-Grid (Grid-Tied), Off-Grid (With Battery), Hybrid (Grid + Battery) | Standard Django validation. | `Sample value` |
| Location (Optional) (`location`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 32. `SolarCalculatorSettingsForm` (`apps.calculator.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Avg daily generation per kw (`avg_daily_generation_per_kw`) | Required | Number | Default: `4.00` | Estimated average kWh generated per kW per day. | `Sample value` |
| Days per month (`days_per_month`) | Required | Number | Default: `30` | Standard Django validation. | `Sample value` |
| Estimated cost per kw residential (`estimated_cost_per_kw_residential`) | Required | Number | Default: `55000.00` | Indicative installation cost per kW (₹) for residential systems. | `Sample value` |
| Estimated cost per kw commercial (`estimated_cost_per_kw_commercial`) | Required | Number | Default: `50000.00` | Indicative installation cost per kW (₹) for commercial systems. | `Sample value` |
| Estimated cost per kw industrial (`estimated_cost_per_kw_industrial`) | Required | Number | Default: `45000.00` | Indicative installation cost per kW (₹) for industrial systems. | `Sample value` |
| Off grid cost multiplier (`off_grid_cost_multiplier`) | Required | Number | Default: `1.25` | Multiplier applied to base cost for off-grid (battery) systems. | `Sample value` |
| Hybrid cost multiplier (`hybrid_cost_multiplier`) | Required | Number | Default: `1.35` | Multiplier applied to base cost for hybrid systems. | `Sample value` |
| Default electricity tariff (`default_electricity_tariff`) | Required | Number | Default: `8.00` | Default tariff per kWh/unit (₹). | `Sample value` |
| System efficiency percent (`system_efficiency_percent`) | Required | Number | Default: `85.00` | Realistic system efficiency factor (%). | `Sample value` |
| Default panel wattage (`default_panel_wattage`) | Required | Number | Default: `540` | Default wattage of a single solar panel (W). | `Sample value` |
| Annual maintenance percent (`annual_maintenance_percent`) | Required | Number | Default: `1.00` | Estimated annual maintenance cost as % of installation cost. | `Sample value` |
| Roof area sqft per kw (`roof_area_sqft_per_kw`) | Required | Number | Default: `100` | Approximate shade-free roof area needed per kW (sq. ft.). | `Sample value` |
| Show subsidy estimate (`show_subsidy_estimate`) | Optional | Checkbox / Switch | Default: `False` | Enable ONLY after verifying current official residential subsidy rules. | `Sample value` |
| Subsidy up to 2kw per kw (`subsidy_up_to_2kw_per_kw`) | Required | Number | Default: `0.00` | Standard Django validation. | `Sample value` |
| Subsidy 2 to 3kw additional (`subsidy_2_to_3kw_additional`) | Required | Number | Default: `0.00` | Standard Django validation. | `Sample value` |
| Subsidy max cap (`subsidy_max_cap`) | Required | Number | Default: `0.00` | Standard Django validation. | `Sample value` |
| Subsidy note (`subsidy_note`) | Optional | Multi-line Text | Default: `Subsidy eligibility and amounts depend s` | Standard Django validation. | `Sample value` |
| Disclaimer text (`disclaimer_text`) | Required | Multi-line Text | Default: `These calculations are estimates only. A` | Standard Django validation. | `Sample value` |

## 33. `QuotationForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Lead (`lead`) | Optional | Hidden (Auto) | Options: [SH-2026-00012] sonika patidar (8827728927) - Converted, [SH-2026-00011] QA-QUICK Test (9876543299) - New, [SH-2026-00010] shree (9589697845) - New, [SH-2026-00009] jaydeep (7997501618) - New, [SH-2026-00008] QA-WA-TEST Rahul (9876543210) - New, [SH-2026-00007] Shayam patidar (9589368455) - New... | Standard Django validation. | `Sample value` |
| Tax mode (`tax_mode`) | Required | Dropdown | Default: `exclusive` / Options: Tax Exclusive (GST added on top), Tax Inclusive (GST included in unit price) | Standard Django validation. | `Sample value` |
| Customer name (`customer_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Phone (`phone`) | Required | Text | - | 7–15 digits; letters rejected. | `9876543210` |
| Email (`email`) | Optional | Email | - | Valid email format (name@domain.com). | `customer@example.com` |
| Address (`address`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| City (`city`) | Optional | Text | - | Standard Django validation. | `Dholana` |
| Customer category (`customer_category`) | Required | Dropdown | Default: `residential` / Options: Residential, Commercial, Industrial, Agricultural, Other | Standard Django validation. | `Sample value` |
| Monthly electricity bill (`monthly_electricity_bill`) | Optional | Number | - | Standard Django validation. | `4000` |
| Monthly consumption kwh (`monthly_consumption_kwh`) | Optional | Number | - | Standard Django validation. | `500` |
| Quotation date (`quotation_date`) | Required | Date (YYYY-MM-DD) | Default: `<function localdate at 0x00000237C1F620C` | Standard Django validation. | `Sample value` |
| Validity date (`validity_date`) | Required | Date (YYYY-MM-DD) | - | Must be >= quotation_date. | `Sample value` |
| Customer notes (`customer_notes`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| System capacity kw (`system_capacity_kw`) | Optional | Number | - | Standard Django validation. | `3.00` |
| Panel wattage (`panel_wattage`) | Optional | Number | - | Standard Django validation. | `Sample value` |
| Number of panels (`number_of_panels`) | Optional | Number | - | Standard Django validation. | `Sample value` |
| Inverter capacity (`inverter_capacity`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| System type (`system_type`) | Required | Dropdown | Default: `on_grid` / Options: On-Grid, Off-Grid, Hybrid, Other | Standard Django validation. | `Sample value` |
| Estimated monthly generation (`estimated_monthly_generation`) | Optional | Number | - | Standard Django validation. | `Sample value` |
| Warranty details (`warranty_details`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Installation scope (`installation_scope`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Technical notes (`technical_notes`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Additional discount (`additional_discount`) | Required | Number | Default: `0.00` | Must be >= 0. | `Sample value` |
| Additional charges (`additional_charges`) | Required | Number | Default: `0.00` | Must be >= 0. | `Sample value` |
| Transportation charges (`transportation_charges`) | Required | Number | Default: `0.00` | Must be >= 0. | `Sample value` |
| Advance payment (`advance_payment`) | Required | Number | Default: `0.00` | Must be >= 0. | `50000.00` |
| Include pm surya ghar (`include_pm_surya_ghar`) | Optional | Checkbox / Switch | Default: `False` | Include optional PM Surya Ghar subsidy informational section (never deducted from payable  | `Sample value` |
| Subsidy estimate note (`subsidy_estimate_note`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |

## 34. `QuotationItemForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Product (`product`) | Optional | Dropdown | Options: Waaree 550W Mono PERC Solar Panel (Waaree), 5kW Hybrid Solar Inverter (Growatt), 150Ah Solar Tubular Battery (Luminous), 5kW Hybrid Solar Inverter (Growatt), GI Rooftop Solar Mounting Structure (Generic), 4 Sq.mm Solar DC Cable (Polycab)... | Standard Django validation. | `Sample value` |
| Service (`service`) | Optional | Dropdown | Options: Residential Solar Installation, Commercial Solar Installation, Industrial Solar Installation, On-Grid Solar Systems, Off-Grid Solar Systems, Hybrid Solar Systems... | Standard Django validation. | `Sample value` |
| Item name (`item_name`) | Required | Text | - | Standard Django validation. | `Sample value` |
| Category (`category`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Brand (`brand`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Model number (`model_number`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Description (`description`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |
| Quantity (`quantity`) | Required | Number | Default: `1.00` | Must be > 0. | `1` |
| Unit (`unit`) | Required | Text | Default: `Nos` | Standard Django validation. | `Set` |
| Unit price (`unit_price`) | Required | Number | Default: `0.00` | Must be >= 0. | `180000.00` |
| Discount type (`discount_type`) | Required | Dropdown | Default: `flat` / Options: Flat (₹), Percent (%) | Standard Django validation. | `Sample value` |
| Discount value (`discount_value`) | Required | Number | Default: `0.00` | Must be >= 0; percent <= 100. | `Sample value` |
| Gst rate (`gst_rate`) | Required | Number | Default: `0.00` | Must be between 0 and 100. | `12.00` |
| Display Order (`display_order`) | Optional | Hidden (Auto) | Default: `0` | Standard Django validation. | `Sample value` |

## 35. `QuotationPaymentForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Amount (`amount`) | Required | Number | - | Must be > 0. | `Sample value` |
| Payment date (`payment_date`) | Required | Date (YYYY-MM-DD) | Default: `<function localdate at 0x00000237C1F620C` | Standard Django validation. | `Sample value` |
| Method (`method`) | Required | Dropdown | Default: `bank_transfer` / Options: Cash, UPI, Bank Transfer / NEFT / RTGS, Cheque, Card, Other | Standard Django validation. | `Sample value` |
| Reference (`reference`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Notes (`notes`) | Optional | Text | - | Standard Django validation. | `Sample value` |

## 36. `QuotationTemplateForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Prefix (`prefix`) | Required | Text | Default: `SOL` | e.g., SOL produces SOL-2026-0001 | `SOL` |
| Include year (`include_year`) | Optional | Checkbox / Switch | Default: `True` | Standard Django validation. | `Sample value` |
| Number padding (`number_padding`) | Required | Number | Default: `4` | Standard Django validation. | `Sample value` |
| Default validity days (`default_validity_days`) | Required | Number | Default: `15` | Standard Django validation. | `Sample value` |
| Default gst rate (`default_gst_rate`) | Required | Number | Default: `13.80` | Standard Django validation. | `Sample value` |
| Default tax mode (`default_tax_mode`) | Required | Dropdown | Default: `exclusive` / Options: Tax Exclusive (GST added on top), Tax Inclusive (GST included in unit price) | Standard Django validation. | `Sample value` |
| Signature image (`signature_image`) | Optional | File / Image Upload | - | Valid image, max 5 MB. | `Sample value` |
| Authorized signatory name (`authorized_signatory_name`) | Optional | Text | - | Standard Django validation. | `Sample value` |
| Authorized signatory title (`authorized_signatory_title`) | Optional | Text | Default: `Authorized Signatory` | Standard Django validation. | `Sample value` |
| Default scope of work (`default_scope_of_work`) | Optional | Multi-line Text | Default: `Supply, delivery, mounting structure ins` | Standard Django validation. | `Sample value` |
| Default payment terms (`default_payment_terms`) | Optional | Multi-line Text | Default: `50% advance with order confirmation
40% ` | Standard Django validation. | `Sample value` |
| Default installation timeline (`default_installation_timeline`) | Optional | Text | Default: `7 to 15 working days from site readiness` | Standard Django validation. | `Sample value` |
| Default warranty terms (`default_warranty_terms`) | Optional | Multi-line Text | Default: `Equipment warranty is provided strictly ` | Standard Django validation. | `Sample value` |
| Default terms and conditions (`default_terms_and_conditions`) | Optional | Multi-line Text | Default: `1. This quotation is valid until the spe` | Standard Django validation. | `Sample value` |
| Footer text (`footer_text`) | Optional | Text | Default: `Thank you for considering our solar ener` | Standard Django validation. | `Sample value` |

## 37. `SalesOrderStatusForm` (`apps.quotations.forms`)

| Field Label (`name`) | Required | Input Type | Default / Options | Validation / Common Error & Fix | Example |
| --- | --- | --- | --- | --- | --- |
| Status (`status`) | Required | Dropdown | Default: `confirmed` / Options: Confirmed, In Progress, Dispatched, Under Installation, Completed, Cancelled | Standard Django validation. | `Sample value` |
| Notes (`notes`) | Optional | Multi-line Text | - | Standard Django validation. | `Sample value` |



---

# Part 6: Troubleshooting Guide

# Troubleshooting Guide — SOLAR HEIGHTS Platform

Sirf is application ke actual implemented features se related common issues aur unke exact solutions:

| Issue / Symptom | Possible Cause | Solution |
| --- | --- | --- |
| **Login fail ("Please enter a correct username and password")** | Wrong username/password, Caps Lock ON, ya account `Inactive` | Credentials verify karein. Super Admin `/accounts/users/` se `is_active` check karein ya `new_password` set karein. |
| **403 Access Denied page** | Logged-in role us page ya lead ke liye authorized nahi hai | Role check karein: Sales Staff sirf *apne assigned* leads/quotes dekh sakte hain; Settings/Subsidy/Orders sirf Admin/Super Admin ke liye hain; Users/Logs/SMTP sirf Super Admin ke liye. |
| **Quick WhatsApp popup submit nahi ho raha** | Name blank/1 char ya invalid mobile number | Valid Name aur 10-digit Indian mobile number (starting 6–9) enter karein. `Requirement` optional hai. |
| **WhatsApp auto-open nahi hua (Quick popup ya Share button)** | Browser popup blocker ne naya tab block kiya | Success box me **Open WhatsApp Now** button click karein ya browser popups allow karein. |
| **Quotation WhatsApp link clickable nahi dikh raha (plain text)** | Server local `http://127.0.0.1:8000` par chal raha hai | WhatsApp `127.0.0.1` / `localhost` ko kabhi clickable link nahi banata. Live HTTPS domain par deploy hone par (ya **SEO Settings → Canonical Base URL** me live domain set karne par) link automatically clickable jayega. |
| **Quotation payment record save nahi ho raha** | Amount `<= 0`, missing Date ya Method | Positive amount, date aur method enter karein; ab top alert banner exact error dikhata hai. Saved payments *Quotation Items* ke neeche **Payment History** table me dikhte hain. |
| **Product secondary photo click karne par change nahi ho rahi** | Old browser JS/CSS cache | Hard refresh (`Ctrl + F5`) karein taaki latest `main.css` aur gallery script load ho. |
| **Legal pages par `#`, `###`, `**` raw dikh rahe hain** | Old browser cache ya custom syntax | Hard refresh (`Ctrl + F5`) karein; legal pages ab `legal_formatter.py` ke through XSS-safe styled HTML aur sticky TOC me render hote hain. |
| **Business Settings save karne par reload ho jata hai par change nahi hota** | Form me kisi field ka validation error (e.g., invalid URL ya regular Maps link) | Top-of-form red **error summary banner** padhein aur highlighted field fix karein. |
| **Google Map embed blank/blocked dikhta hai** | Regular Google Maps share URL (`maps.app.goo.gl` / `/maps/place/`) paste kiya gaya hai | Google Maps par **Share → Embed a map → Copy HTML** use karein aur `<iframe>` ya `https://www.google.com/maps/embed?...` URL save karein. |
| **Image upload reject ho jata hai** | File size > 5 MB ya unsupported extension ya corrupted image | Valid `JPG`, `JPEG`, `PNG`, `WEBP`, `GIF` ya `SVG` image `5 MB` se chhoti upload karein. |
| **Profile avatar topbar me nahi dikh raha** | Upload save nahi hua ya browser cache purana hai | `/accounts/profile/` par file choose karke **Save Profile** dabayein, phir `Ctrl + F5` refresh karein. |
| **Quotation save error ("Validity date cannot be earlier...")** | `Valid Until` date `Quotation Date` se pehle ki hai | `Valid Until` ko quotation date ya uske baad ki date set karein. |
| **Quotation save error (negative qty/price/GST)** | Qty `<= 0`, Price `< 0`, Discount `% > 100`, ya GST `< 0 / > 100` | Positive quantity aur valid range values enter karein; top red summary banner check karein. |
| **Quotation me subsidy Grand Total se minus nahi ho rahi** | **Intentional compliance rule!** | PM Surya Ghar subsidy estimate sirf informational hai; kabhi Grand Total, Advance ya Balance se minus nahi hoti. |
| **PDF email fail ("SMTP email is not configured")** | Valid SMTP server details disabled ya missing hain | Super Admin `/dashboard/settings/email/` me SMTP Host/Port/Username/Password/From Email save karke **Enable** karein aur **Send Test Email** se verify karein. |
| **Quotation PDF shared link 404 dikhta hai** | Signed token expire ho gaya (default 14 days) ya link tampered/incomplete hai | Quotation detail page se naya secure link copy/share karein. |
| **Testimonial public page par nahi dikh raha** | Testimonial abhi `Pending` (unapproved) state me hai | `/dashboard/cms/testimonials/` par jakar **Approve** button click karein. |
| **Menu link ya public page 404 dikh raha hai** | Us module ko Admin ne **Modules** me disable kiya hua hai | Super Admin `/dashboard/settings/modules/` me check karke module **Enable** karein (data safe rehta hai). |
| **Solar Calculator error ("Please enter either...")** | Dono Monthly Bill aur Monthly Units blank/0 hain | Dono me se kam se kam ek positive number dalein. |
| **Production server startup crash (`ImproperlyConfigured`)** | `DJANGO_DEBUG=False` ke saath `DJANGO_SECRET_KEY` missing ya weak hai | Render env vars me strong random `DJANGO_SECRET_KEY` set karein. |
| **Render par uploaded images gayab ho gayi** | Render free filesystem ephemeral hota hai | `USE_CLOUDINARY=True` aur valid Cloudinary credentials set karein (README dekhein). |


---

# Part 7: Feature Coverage Checklist (42 / 42 Mapped)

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


---

# Part 8: Complete Website Feature & Route Inventory (36 Models / 112 Routes)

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
