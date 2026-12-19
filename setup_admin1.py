import os

root = r'C:\Users\harshwardhan\Documents\emailauto\mailboost'

# accounts/admin.py
with open(os.path.join(root, 'accounts', 'admin.py'), 'w') as f:
    f.write("from django.contrib import admin\n")
    f.write("from .models import UserProfile, UserSession\n\n")
    f.write("@admin.register(UserProfile)\n")
    f.write("class UserProfileAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('user', 'user_type', 'phone_number', 'company_name')\n")
    f.write("    list_filter = ('user_type',)\n")
    f.write("    search_fields = ('user__username', 'phone_number', 'company_name')\n\n")
    f.write("@admin.register(UserSession)\n")
    f.write("class UserSessionAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('user', 'session_key', 'created_at')\n")
    f.write("    search_fields = ('user__username', 'session_key')\n")

# subscribers/admin.py
with open(os.path.join(root, 'subscribers', 'admin.py'), 'w') as f:
    f.write("from django.contrib import admin\n")
    f.write("from .models import Subscriber, ContactList\n\n")
    f.write("@admin.register(Subscriber)\n")
    f.write("class SubscriberAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('email', 'full_name', 'status', 'source', 'date_joined')\n")
    f.write("    list_filter = ('status', 'source', 'date_joined')\n")
    f.write("    search_fields = ('email', 'full_name')\n\n")
    f.write("@admin.register(ContactList)\n")
    f.write("class ContactListAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('name', 'description', 'subscriber_count', 'is_public')\n")
    f.write("    list_filter = ('is_public',)\n")
    f.write("    search_fields = ('name', 'description')\n")

# campaigns/admin.py
with open(os.path.join(root, 'campaigns', 'admin.py'), 'w') as f:
    f.write("from django.contrib import admin\n")
    f.write("from .models import Campaign, CampaignRecipient\n\n")
    f.write("@admin.register(Campaign)\n")
    f.write("class CampaignAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('name', 'subject', 'sender_email', 'status', 'created_at')\n")
    f.write("    list_filter = ('status', 'campaign_date', 'created_at')\n")
    f.write("    search_fields = ('name', 'subject', 'sender_email')\n\n")
    f.write("@admin.register(CampaignRecipient)\n")
    f.write("class CampaignRecipientAdmin(admin.ModelAdmin):\n")
    f.write("    list_display = ('campaign', 'subscriber', 'status', 'sent_at')\n")
    f.write("    list_filter = ('status', 'campaign')\n")
    f.write("    search_fields = ('campaign__name', 'subscriber__email')\n")

print('admin.py files created for accounts, subscribers, campaigns')