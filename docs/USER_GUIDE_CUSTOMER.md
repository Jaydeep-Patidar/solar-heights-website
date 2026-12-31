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
