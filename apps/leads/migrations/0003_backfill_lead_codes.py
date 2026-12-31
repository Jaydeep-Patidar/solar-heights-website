from django.db import migrations


def backfill_lead_codes(apps, schema_editor):
    Lead = apps.get_model("leads", "Lead")
    LeadSequence = apps.get_model("leads", "LeadSequence")

    prefix = "SH"
    for lead in Lead.objects.filter(lead_code__isnull=True).order_by("created_at", "id"):
        year = lead.created_at.year if lead.created_at else 2026
        seq, _ = LeadSequence.objects.get_or_create(
            prefix=prefix,
            year=year,
            defaults={"last_number": 0},
        )
        seq.last_number += 1
        seq.save(update_fields=["last_number"])
        lead.lead_code = f"{prefix}-{year}-{str(seq.last_number).zfill(5)}"
        lead.save(update_fields=["lead_code"])


class Migration(migrations.Migration):
    dependencies = [
        ("leads", "0002_lead_enquiry_type_lead_lead_code_and_more"),
    ]

    operations = [
        migrations.RunPython(backfill_lead_codes, migrations.RunPython.noop),
    ]
