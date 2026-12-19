from django.contrib import admin
from .models import Subscriber, ContactList


@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'full_name', 'subscription_status', 'source', 'date_joined')
    list_filter = ('subscription_status', 'source', 'date_joined')
    search_fields = ('email', 'full_name')


@admin.register(ContactList)
class ContactListAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'subscriber_count', 'is_public')
    list_filter = ('is_public',)
    search_fields = ('name', 'description')
