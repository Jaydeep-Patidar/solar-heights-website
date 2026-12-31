from django.contrib import admin
from .models import ContactEnquiry, FollowUp, Lead, LeadActivity, LeadNote, LeadSequence

admin.site.register(ContactEnquiry)
admin.site.register(Lead)
admin.site.register(LeadSequence)
admin.site.register(LeadNote)
admin.site.register(LeadActivity)
admin.site.register(FollowUp)
