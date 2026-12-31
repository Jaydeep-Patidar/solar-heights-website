from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from django.db import transaction
from django.utils import timezone

from .models import Quotation, QuotationActivityLog, QuotationItem, QuotationTax, SalesOrder

TWOPLACES = Decimal("0.01")


def _q2(val) -> Decimal:
    return Decimal(str(val or "0")).quantize(TWOPLACES, rounding=ROUND_HALF_UP)


def calculate_quotation_totals(quotation: Quotation) -> Quotation:
    """Server-side authoritative calculation of item totals, GST breakdowns, and quotation summary."""
    items = list(quotation.items.all())
    tax_mode = quotation.tax_mode or "exclusive"

    subtotal = Decimal("0.00")
    item_discount_total = Decimal("0.00")
    gross_taxable_sum = Decimal("0.00")
    item_gst_buckets = defaultdict(lambda: {"taxable": Decimal("0.00"), "tax": Decimal("0.00")})

    computed_items = []
    for item in items:
        qty = max(Decimal("0.00"), _q2(item.quantity))
        unit_price = max(Decimal("0.00"), _q2(item.unit_price))
        gst_rate = max(Decimal("0.00"), min(Decimal("100.00"), _q2(item.gst_rate)))
        disc_val = max(Decimal("0.00"), _q2(item.discount_value))

        line_gross = _q2(qty * unit_price)
        if item.discount_type == "percent":
            disc_amt = _q2(line_gross * min(disc_val, Decimal("100.00")) / Decimal("100"))
        else:
            disc_amt = min(line_gross, disc_val)

        net_after_disc = max(Decimal("0.00"), _q2(line_gross - disc_amt))

        if tax_mode == "inclusive" and gst_rate > 0:
            divisor = Decimal("1.00") + (gst_rate / Decimal("100"))
            taxable = _q2(net_after_disc / divisor)
            gst_amt = _q2(net_after_disc - taxable)
            line_total = net_after_disc
        else:
            taxable = net_after_disc
            gst_amt = _q2(taxable * gst_rate / Decimal("100"))
            line_total = _q2(taxable + gst_amt)

        item.discount_amount = disc_amt
        item.taxable_amount = taxable
        item.gst_amount = gst_amt
        item.line_total = line_total
        computed_items.append(item)

        subtotal += line_gross
        item_discount_total += disc_amt
        gross_taxable_sum += taxable
        item_gst_buckets[gst_rate]["taxable"] += taxable
        item_gst_buckets[gst_rate]["tax"] += gst_amt

    additional_discount = max(Decimal("0.00"), _q2(quotation.additional_discount))
    additional_charges = max(Decimal("0.00"), _q2(quotation.additional_charges))
    transportation_charges = max(Decimal("0.00"), _q2(quotation.transportation_charges))
    advance_payment = max(Decimal("0.00"), _q2(quotation.advance_payment))

    with transaction.atomic():
        for item in computed_items:
            item.save(update_fields=["discount_amount", "taxable_amount", "gst_amount", "line_total"])

        # Allocate additional discount proportionally across tax buckets for accurate GST summary
        effective_additional_disc = min(additional_discount, gross_taxable_sum)
        final_taxable = Decimal("0.00")
        final_gst = Decimal("0.00")
        quotation.tax_breakdowns.all().delete()

        if gross_taxable_sum > 0 and effective_additional_disc > 0:
            disc_ratio = (gross_taxable_sum - effective_additional_disc) / gross_taxable_sum
        else:
            disc_ratio = Decimal("1.00")

        for rate in sorted(item_gst_buckets.keys()):
            bucket = item_gst_buckets[rate]
            adj_taxable = _q2(bucket["taxable"] * disc_ratio)
            adj_gst = _q2(adj_taxable * rate / Decimal("100"))
            final_taxable += adj_taxable
            final_gst += adj_gst
            if rate > 0:
                QuotationTax.objects.create(
                    quotation=quotation,
                    tax_name=f"GST @ {rate:.2f}%",
                    rate=rate,
                    taxable_amount=adj_taxable,
                    tax_amount=adj_gst,
                )

        # Ensure exact consistency when there's no additional discount
        if effective_additional_disc == 0:
            final_taxable = _q2(gross_taxable_sum)
            final_gst = _q2(sum(b["tax"] for b in item_gst_buckets.values()))

        grand_total = _q2(final_taxable + final_gst + additional_charges + transportation_charges)
        remaining_balance = _q2(max(Decimal("0.00"), grand_total - advance_payment))

        quotation.subtotal = _q2(subtotal)
        quotation.item_discount_total = _q2(item_discount_total)
        quotation.additional_discount = effective_additional_disc
        quotation.taxable_amount = final_taxable
        quotation.gst_total = final_gst
        quotation.additional_charges = additional_charges
        quotation.transportation_charges = transportation_charges
        quotation.grand_total = grand_total
        quotation.advance_payment = advance_payment
        quotation.remaining_balance = remaining_balance
        quotation.save(update_fields=[
            "subtotal",
            "item_discount_total",
            "additional_discount",
            "taxable_amount",
            "gst_total",
            "additional_charges",
            "transportation_charges",
            "grand_total",
            "advance_payment",
            "remaining_balance",
            "updated_at",
        ])

    return quotation


def convert_quotation_to_order(quotation: Quotation, user=None) -> tuple[SalesOrder, bool]:
    """Convert an accepted quotation into a SalesOrder safely (no duplicates)."""
    if quotation.status != Quotation.Status.ACCEPTED:
        raise ValueError("Only accepted quotations can be converted into orders.")

    existing = SalesOrder.objects.filter(quotation=quotation).first()
    if existing:
        return existing, False

    with transaction.atomic():
        locked_q = Quotation.objects.select_for_update().get(pk=quotation.pk)
        existing = SalesOrder.objects.filter(quotation=locked_q).first()
        if existing:
            return existing, False

        order_number = f"ORD-{locked_q.quotation_number}"
        order = SalesOrder.objects.create(
            order_number=order_number,
            quotation=locked_q,
            customer_name=locked_q.customer_name,
            phone=locked_q.phone,
            email=locked_q.email,
            address=f"{locked_q.address}, {locked_q.city}".strip(", "),
            system_capacity_kw=locked_q.system_capacity_kw,
            total_amount=locked_q.grand_total,
            advance_amount=locked_q.advance_payment,
            balance_amount=locked_q.remaining_balance,
            converted_by=user if getattr(user, "is_authenticated", False) else None,
            order_date=timezone.localdate(),
        )
        QuotationActivityLog.objects.create(
            quotation=locked_q,
            actor=user if getattr(user, "is_authenticated", False) else None,
            action="Converted to Order",
            description=f"Converted to Sales Order {order.order_number}.",
            revision_number=locked_q.revision_number,
        )
        if locked_q.lead_id:
            from apps.leads.models import Lead, LeadActivity
            lead = locked_q.lead
            if lead.status != Lead.Status.CONVERTED:
                lead.status = Lead.Status.CONVERTED
                lead.save(update_fields=["status", "updated_at"])
            LeadActivity.objects.create(
                lead=lead,
                actor=user if getattr(user, "is_authenticated", False) else None,
                action="Converted",
                description=f"Lead converted to order {order.order_number} from quotation {locked_q.quotation_number}.",
            )
    return order, True
