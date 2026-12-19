from django.contrib import admin
from .models import Campaign, CampaignRecipient

@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'sender_email', 'status', 'created_at')
    list_filter = ('status', 'campaign_date', 'created_at')
    search_fields = ('name', 'subject', 'sender_email')

@admin.register(CampaignRecipient)
class CampaignRecipientAdmin(admin.ModelAdmin):
    list_display = ('campaign', 'subscriber', 'status', 'sent_at')
    list_filter = ('status', 'campaign')
    search_fields = ('campaign__name', 'subscriber__email')
