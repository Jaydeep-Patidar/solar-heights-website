# Solar Business Website & Management Platform

A production-ready, modular Django platform built from scratch for solar dealerships, installers, distributors, manufacturers, EPCs, and consultants. It combines a dynamic public website, CMS, role-based admin dashboard, Lead CRM, Solar Savings Calculator, Quotation Management System with A4 ReportLab PDFs, WhatsApp integration, optional SMTP email delivery, and Sales Order management.

## Architecture

- **`config/`**: Django project settings, URL routing, WSGI/ASGI, WhiteNoise static handling, conditional Cloudinary media storage, PostgreSQL (`DATABASE_URL`) / SQLite fallback.
- **`apps/accounts/`**: Custom `User` model with backend-enforced roles (`super_admin`, `admin`, `content_manager`, `sales_staff`), authentication, user management, and centralized `ActivityLog`.
- **`apps/core/`**: Dynamic `BusinessSettings`, `BusinessType`, `WebsiteModule` (enable/disable without deleting records), `HomepageSection`, `NavigationItem`, `SubsidyContent`, `WebsiteSEOSettings`, `EmailSettings`, context processors, WhatsApp URL builder, INR formatter, sitemap/robots/error pages, and the Admin Dashboard overview.
- **`apps/cms/`**: `ServiceCategory`, `Service`, `ProductCategory`, `Product`, `ProductImage`, `Project`, `ProjectImage`, `Testimonial` (approval-gated), and `FAQ`.
- **`apps/leads/`**: Public Contact & Get a Quote forms (with honeypot spam protection & cache rate limiting), `Lead` CRM (duplicate detection, assignment, statuses, internal notes, follow-ups, activity history, CSV export, soft delete), and direct **Lead → Quotation** prefill handoff.
- **`apps/calculator/`**: Database-configurable `SolarCalculatorSettings` and validated backend calculation service (`calculate_solar_estimate`) with separate optional subsidy handling.
- **`apps/quotations/`**: `QuotationTemplate`, concurrency-safe `QuotationSequence` (`SOL-YYYY-0001`), immutable historical snapshots on `Quotation`, unlimited dynamic `QuotationItem`s (catalog or custom), item-wise discounts & GST (tax-exclusive or tax-inclusive), ReportLab multi-page A4 PDF generator (`pdf.py`), time-limited signed share URLs, SMTP email sharing with delivery logs, `QuotationPayment`, and duplicate-safe `SalesOrder` conversion.

> **Scope note:** Enabling/disabling and configuring existing modules requires zero code changes. Genuinely new custom business workflows outside the included modules may require future development.

## Initial Business Defaults

All business information is stored in the database (`BusinessSettings`) and seeded with safe placeholders:
- **Business Name:** `[BUSINESS NAME]` (update in *Dashboard → Business Settings*)
- **Business Type:** `Solar Dealership` (switchable among 8 built-in types or custom types)
- **Location:** `Dholana, Barnagar Road, Madhya Pradesh, India`
- **Phone / WhatsApp:** `8959229474`
- **GSTIN:** Empty & hidden until entered and marked verified
- **Reviews / Subsidies:** Zero fabricated testimonials or unverified subsidy guarantees

## Local Development Setup

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt

copy .env.example .env
# Edit .env with a secure DJANGO_SECRET_KEY and optional INIT_ADMIN_PASSWORD

python manage.py migrate
python manage.py seed_defaults
python manage.py createsuperuser   # if INIT_ADMIN_PASSWORD was not set
python manage.py runserver
```

- Public website: `http://127.0.0.1:8000/`
- Management dashboard: `http://127.0.0.1:8000/dashboard/`
- Django admin: `http://127.0.0.1:8000/django-admin/`

## Running Automated Tests

```powershell
python manage.py test
```

## Production Deployment (Render)

1. Push repository to GitHub (`.env`, `db.sqlite3`, `media/`, and `staticfiles/` are gitignored).
2. Create a PostgreSQL database and Web Service on Render (or use the included `render.yaml` Blueprint).
3. Configure environment variables from `.env.example`:
   - `DJANGO_SECRET_KEY` (strong random value)
   - `DJANGO_DEBUG=False`
   - `DATABASE_URL` (Render PostgreSQL connection string)
   - `DJANGO_ALLOWED_HOSTS` & `CSRF_TRUSTED_ORIGINS` (your Render URL and later your custom domain)
   - `USE_CLOUDINARY=True`, `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET` (essential on Render because free service filesystems are ephemeral!)
   - `SECURE_SSL_REDIRECT=True`, `SESSION_COOKIE_SECURE=True`, `CSRF_COOKIE_SECURE=True`
4. Render build command: `./build.sh`
5. Render start command: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
6. After deploying, log into `/dashboard/` and configure Business Settings, Branding/Logo, SMTP Email Settings, Quotation Template, Products, and Project Photos.

## Database Backup & Restore (PostgreSQL)

```bash
# Backup
pg_dump "$DATABASE_URL" --format=custom --file=solar_backup_$(date +%Y%m%d).dump

# Restore
pg_restore --clean --no-owner --dbname="$DATABASE_URL" solar_backup_YYYYMMDD.dump
```
