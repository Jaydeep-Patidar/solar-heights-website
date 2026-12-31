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
