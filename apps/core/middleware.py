"""
Lightweight bilingual routing middleware for English (/en/) and Hindi (/hi/).

- Preserves ALL existing unprefixed URLs (/, /about/, /services/, etc.) as English default (200 OK).
- Serves /en/... and /hi/... seamlessly against the SAME Django URL patterns (no duplication).
- Keeps dashboard, accounts, django-admin, static, media, and API routes untouched.
- Sets request.LANGUAGE_CODE and syncs the solar_lang cookie cleanly.
"""
from django.utils import translation

from .translations import normalize_lang, strip_lang_prefix

NON_LOCALIZED_PREFIXES = (
    "/dashboard/",
    "/accounts/",
    "/django-admin/",
    "/static/",
    "/media/",
    "/sitemap.xml",
    "/robots.txt",
    "/q/",
)


class BilingualRoutingMiddleware:
    COOKIE_NAME = "solar_lang"

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        orig_path = request.path_info or "/"
        explicit_lang = None
        rewrite_to = None

        if orig_path == "/hi" or orig_path.startswith("/hi/"):
            explicit_lang = "hi"
            rewrite_to = strip_lang_prefix(orig_path)
        elif orig_path == "/en" or orig_path.startswith("/en/"):
            explicit_lang = "en"
            rewrite_to = strip_lang_prefix(orig_path)

        if explicit_lang:
            lang = explicit_lang
            # Rewrite path_info internally so all existing URLs work under /en/ and /hi/
            request.original_path = orig_path
            request.path_info = rewrite_to
            request.path = rewrite_to
        else:
            request.original_path = orig_path
            if any(orig_path.startswith(p) for p in NON_LOCALIZED_PREFIXES):
                lang = "en"
            else:
                # For API/POST or unprefixed visits, honor explicit header/cookie, default to 'en'
                hdr = request.headers.get("X-Solar-Lang")
                cookie_lang = request.COOKIES.get(self.COOKIE_NAME)
                lang = normalize_lang(hdr or cookie_lang or "en")

        request.LANGUAGE_CODE = lang
        request.has_lang_prefix = bool(explicit_lang)
        translation.activate(lang)

        try:
            response = self.get_response(request)
        finally:
            translation.deactivate()

        if explicit_lang and response.status_code < 400:
            response.set_cookie(
                self.COOKIE_NAME,
                explicit_lang,
                max_age=365 * 24 * 3600,
                samesite="Lax",
                path="/",
            )
        return response
