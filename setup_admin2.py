import os

root = r'C:\Users\harshwardhan\Documents\emailauto\mailboost'

# templates_manager/admin.py
with open(os.path.join(root, 'templates_manager', 'admin.py'), 'w') as f:
    f.write("from django.contrib import admin\n")
    f.write("from .models import EmailTemplate\n\n")
    f.write("@admin.register(EmailTemplate)\n")
    f.write("class EmailTemplateAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('name', 'category', 'title', 'times_used', 'is_active')\n")
    f.write("    list_filter = ('category', 'is_active')\n")
    f.write("    search_fields = ('name', 'title', 'subject_template')\n")

# automation/admin.py
with open(os.path.join(root, 'automation', 'admin.py'), 'w') as f:
    f.write("from django.contrib import admin\n")
    f.write("from .models import AutomationWorkflow, AutomationExecution\n\n")
    f.write("@admin.register(AutomationWorkflow)\n")
    f.write("class AutomationWorkflowAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('name', 'trigger_type', 'status', 'times_triggered', 'times_completed')\n")
    f.write("    list_filter = ('trigger_type', 'status')\n")
    f.write("    search_fields = ('name', 'trigger_type')\n\n")
    f.write("@admin.register(AutomationExecution)\n")
    f.write("class AutomationExecutionAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('workflow', 'subscriber', 'triggered_at', 'status')\n")
    f.write("    list_filter = ('status', 'workflow')\n")
    f.write("    search_fields = ('workflow__name', 'subscriber__email')\n")

# analytics/admin.py
with open(os.path.join(root, 'analytics', 'admin.py'), 'w') as f:
    f.write("from django.contrib import admin\n")
    f.write("from .models import CampaignAnalytics, SubscriberGrowth\n\n")
    f.write("@admin.register(CampaignAnalytics)\n")
    f.write("class CampaignAnalyticsAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('campaign', 'date', 'emails_sent', 'emails_delivered', 'open_rate', 'click_rate')\n")
    f.write("    list_filter = ('date',)\n")
    f.write("    search_fields = ('campaign__name',)\n\n")
    f.write("@admin.register(SubscriberGrowth)\n")
    f.write("class SubscriberGrowthAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('date', 'new_subscribers', 'total_subscribers')\n")
    f.write("    date_hierarchy = 'date'\n")

# reports/admin.py
with open(os.path.join(root, 'reports', 'admin.py'), 'w') as f:
    f.write("from django.contrib import admin\n")
    f.write("from .models import CampaignReport, ReportExport\n\n")
    f.write("@admin.register(CampaignReport)\n")
    f.write("class CampaignReportAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('campaign', 'report_type', 'generated_at')\n")
    f.write("    list_filter = ('report_type', 'generated_at')\n")
    f.write("    search_fields = ('campaign__name',)\n\n")
    f.write("@admin.register(ReportExport)\n")
    f.write("class ReportExportAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('report', 'format', 'exported_at')\n")
    f.write("    list_filter = ('format',)\n")

# notifications/admin.py
with open(os.path.join(root, 'notifications', 'admin.py'), 'w') as f:
    f.write("from django.contrib import admin\n")
    f.write("from .models import Notification\n\n")
    f.write("@admin.register(Notification)\n")
    f.write("class NotificationAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('user', 'title', 'notification_type', 'is_read', 'created_at')\n")
    f.write("    list_filter = ('notification_type', 'is_read', 'created_at')\n")
    f.write("    search_fields = ('user__username', 'title')\n")
    f.write("    readonly_fields = ('created_at',)\n")

print('admin.py files created for remaining apps')