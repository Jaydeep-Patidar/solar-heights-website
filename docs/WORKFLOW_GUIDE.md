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
