from django.contrib import admin
from .models import (
    Quotation,
    QuotationActivityLog,
    QuotationItem,
    QuotationPayment,
    QuotationSequence,
    QuotationTax,
    QuotationTemplate,
    SalesOrder,
)

admin.site.register(QuotationTemplate)
admin.site.register(QuotationSequence)
admin.site.register(Quotation)
admin.site.register(QuotationItem)
admin.site.register(QuotationTax)
admin.site.register(QuotationPayment)
admin.site.register(QuotationActivityLog)
admin.site.register(SalesOrder)
