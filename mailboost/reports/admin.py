from django.contrib import admin
from .models import CampaignReport, ReportExport

@admin.register(CampaignReport)
class CampaignReportAdmin(admin.ModelAdmin):
    list_display = ('campaign', 'report_type', 'generated_at')
    list_filter = ('report_type', 'generated_at')
    search_fields = ('campaign__name',)

@admin.register(ReportExport)
class ReportExportAdmin(admin.ModelAdmin):
    list_display = ('report', 'format', 'exported_at')
    list_filter = ('format',)
