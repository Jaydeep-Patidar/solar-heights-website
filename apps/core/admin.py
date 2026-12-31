from django.contrib import admin
from .models import (
    BusinessSettings,
    BusinessType,
    EmailSettings,
    GovernmentResource,
    HomepageSection,
    NavigationItem,
    SubsidyAuditLog,
    SubsidyContent,
    WebsiteModule,
    WebsiteSEOSettings,
)

admin.site.register(BusinessType)
admin.site.register(BusinessSettings)
admin.site.register(WebsiteModule)
admin.site.register(HomepageSection)
admin.site.register(NavigationItem)
admin.site.register(SubsidyContent)
admin.site.register(SubsidyAuditLog)
admin.site.register(GovernmentResource)
admin.site.register(WebsiteSEOSettings)
admin.site.register(EmailSettings)
