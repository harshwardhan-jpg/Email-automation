#!/usr/bin/env python
"""MailBoost Project Setup Script - Part 1: accounts and subscribers admin"""
import os

PROJECT_ROOT = r'C:\Users\harshwardhan\Documents\emailauto\mailboost'

# 1. Create accounts admin.py
accounts_admin = os.path.join(PROJECT_ROOT, 'accounts', 'admin.py')
os.makedirs(os.path.dirname(accounts_admin), exist_ok=True)
with open(accounts_admin, 'w') as f:
    f.write("""from django.contrib import admin
from .models import UserProfile, UserSession


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'user_type', 'phone_number', 'company_name')
    list_filter = ('user_type',)
    search_fields = ('user__username', 'phone_number', 'company_name')


@admin.register(UserSession)
class UserSessionAdmin(admin.ModelAdmin):
    list_display = ('user', 'session_key', 'created_at')
    search_fields = ('user__username', 'session_key')
""")
print(f"Created {accounts_admin}")

# 2. Create subscribers admin.py
subscribers_admin = os.path.join(PROJECT_ROOT, 'subscribers', 'admin.py')
os.makedirs(os.path.dirname(subscribers_admin), exist_ok=True)
with open(subscribers_admin, 'w') as f:
    f.write("""from django.contrib import admin
from .models import Subscriber, ContactList


@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'full_name', 'status', 'source', 'date_joined')
    list_filter = ('status', 'source', 'date_joined')
    search_fields = ('email', 'full_name')


@admin.register(ContactList)
class ContactListAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'subscriber_count', 'is_public')
    list_filter = ('is_public',)
    search_fields = ('name', 'description')
""")
print(f"Created {subscribers_admin}")

print("Part 1 complete: accounts and subscribers admin files")