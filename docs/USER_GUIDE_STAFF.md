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
