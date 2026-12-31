from django.core import signing
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone

from .models import Quotation, QuotationActivityLog
from .pdf import generate_quotation_pdf


def shared_quotation_pdf_view(request, token):
    """Time-limited, cryptographically signed PDF download link for WhatsApp/email sharing."""
    try:
        pk = Quotation.verify_share_token(token)
    except signing.SignatureExpired:
        raise Http404("This quotation link has expired. Please request a fresh link.")
    except signing.BadSignature:
        raise Http404("Invalid quotation link.")

    quotation = get_object_or_404(Quotation.objects.filter(is_deleted=False), pk=pk)

    # Reliably mark as Viewed only when opened via external customer share link
    if quotation.status == Quotation.Status.SENT and not request.user.is_authenticated:
        quotation.status = Quotation.Status.VIEWED
        quotation.viewed_at = timezone.now()
        quotation.save(update_fields=["status", "viewed_at", "updated_at"])
        QuotationActivityLog.objects.create(
            quotation=quotation,
            action="Viewed",
            description="Customer opened the quotation PDF via secure shared link.",
            revision_number=quotation.revision_number,
        )

    pdf_bytes = generate_quotation_pdf(quotation)
    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = f'inline; filename="{quotation.quotation_number}.pdf"'
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response
