from django.contrib import admin
from .models import AutomationWorkflow, AutomationExecution

@admin.register(AutomationWorkflow)
class AutomationWorkflowAdmin(admin.ModelAdmin):
    list_display = ('name', 'trigger_type', 'status', 'times_triggered', 'times_completed')
    list_filter = ('trigger_type', 'status')
    search_fields = ('name', 'trigger_type')

@admin.register(AutomationExecution)
class AutomationExecutionAdmin(admin.ModelAdmin):
    list_display = ('workflow', 'subscriber', 'triggered_at', 'status')
    list_filter = ('status', 'workflow')
    search_fields = ('workflow__name', 'subscriber__email')
