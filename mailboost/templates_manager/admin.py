from django.contrib import admin
from .models import EmailTemplate

@admin.register(EmailTemplate)
class EmailTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'title', 'times_used', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'title', 'subject_template')
