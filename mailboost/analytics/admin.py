from django.contrib import admin
from .models import CampaignAnalytics, SubscriberGrowth

@admin.register(CampaignAnalytics)
class CampaignAnalyticsAdmin(admin.ModelAdmin):
    list_display = ('campaign', 'date', 'emails_sent', 'emails_delivered', 'open_rate', 'click_rate')
    list_filter = ('date',)
    search_fields = ('campaign__name',)

@admin.register(SubscriberGrowth)
class SubscriberGrowthAdmin(admin.ModelAdmin):
    list_display = ('date', 'new_subscribers', 'total_subscribers')
    date_hierarchy = 'date'
