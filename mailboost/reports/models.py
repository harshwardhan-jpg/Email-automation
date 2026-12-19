from django.db import models
from django.contrib.auth.models import User

class CampaignReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    campaign = models.ForeignKey('campaigns.Campaign', on_delete=models.CASCADE, related_name='reports')
    generated_at = models.DateTimeField(auto_now_add=True)
    report_type = models.CharField(max_length=50, choices=[('summary', 'Summary'), ('detailed', 'Detailed'), ('export', 'Export')])
    file_path = models.CharField(max_length=500, blank=True)
    file_format = models.CharField(max_length=10, blank=True)

    class Meta:
        verbose_name = 'Campaign Report'
        verbose_name_plural = 'Campaign Reports'

    def __str__(self):
        return f"{self.campaign.name} - {self.get_report_type_display()}"


class ReportExport(models.Model):
    report = models.ForeignKey(CampaignReport, on_delete=models.CASCADE, related_name='exports')
    exported_at = models.DateTimeField(auto_now_add=True)
    format = models.CharField(max_length=10)
    record_count = models.IntegerField(default=0)
    file_size = models.IntegerField(default=0)

    class Meta:
        verbose_name = 'Report Export'
        verbose_name_plural = 'Report Exports'

    def __str__(self):
        return f"{self.report.campaign.name} - {self.format}"
