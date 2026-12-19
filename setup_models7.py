import os

root = r'C:\Users\harshwardhan\Documents\emailauto\mailboost'

# reports/models.py
with open(os.path.join(root, 'reports', 'models.py'), 'w') as f:
    f.write("from django.db import models\n")
    f.write("from django.contrib.auth.models import User\n\n")
    f.write('class CampaignReport(models.Model):\n')
    f.write("    user = models.ForeignKey(User, on_delete=models.CASCADE)\n")
    f.write("    campaign = models.ForeignKey('campaigns.Campaign', on_delete=models.CASCADE, related_name='reports')\n")
    f.write("    generated_at = models.DateTimeField(auto_now_add=True)\n")
    f.write("    report_type = models.CharField(max_length=50, choices=[('summary', 'Summary'), ('detailed', 'Detailed'), ('export', 'Export')])\n")
    f.write("    file_path = models.CharField(max_length=500, blank=True)\n")
    f.write("    file_format = models.CharField(max_length=10, blank=True)\n\n")
    f.write('    class Meta:\n')
    f.write("        verbose_name = 'Campaign Report'\n")
    f.write("        verbose_name_plural = 'Campaign Reports'\n\n")
    f.write('    def __str__(self):\n')
    f.write("        return f\"{self.campaign.name} - {self.get_report_type_display()}\"\n\n")
    f.write("\n")
    f.write('class ReportExport(models.Model):\n')
    f.write("    report = models.ForeignKey(CampaignReport, on_delete=models.CASCADE, related_name='exports')\n")
    f.write("    exported_at = models.DateTimeField(auto_now_add=True)\n")
    f.write("    format = models.CharField(max_length=10)\n")
    f.write("    record_count = models.IntegerField(default=0)\n")
    f.write("    file_size = models.IntegerField(default=0)\n\n")
    f.write('    class Meta:\n')
    f.write("        verbose_name = 'Report Export'\n")
    f.write("        verbose_name_plural = 'Report Exports'\n\n")
    f.write('    def __str__(self):\n')
    f.write("        return f\"{self.report.campaign.name} - {self.format}\"\n")

print('reports/models.py created')