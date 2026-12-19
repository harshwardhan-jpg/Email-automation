from django.contrib import admin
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
