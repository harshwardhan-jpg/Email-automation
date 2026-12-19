#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to path
sys.path.insert(0, r'C:\Users\harshwardhan\Documents\emailauto')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mailboost.settings')

# Setup Django
django.setup()

from django.db import models
from django.contrib.auth.models import User

# Create accounts models.py content
accounts_models = '''from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """Extended user profile for MailBoost."""
    USER_TYPE_CHOICES = [
        ('admin', 'Admin'),
        ('user', 'Regular User'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='user')
    phone_number = models.CharField(max_length=20, blank=True)
    company_name = models.CharField(max_length=100, blank=True)
    address = models.CharField(max_length=200, blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    is_email_verified = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login_ip = models.GenericIPAddressField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.user_type}"
    
    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"


class UserSession(modelsModel):
    """User session tracking."""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    session_key = models.CharField(max_length=40)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expired_at = models.DateTimeField(blank=True, null=True)
    
    def __str__(self):
        return f"Session for {self.user.username} - {self.session_key[:8]}..."
'''

# Write accounts models
accounts_path = r'C:\Users\harshwardhan\Documents\emailauto\mailboost\accounts\models.py'
with open(accounts_path, 'w') as f:
    f.write(accounts_models)

print("Accounts models created successfully")