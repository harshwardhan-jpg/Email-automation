from django.db import models
from django.contrib.auth.models import User

class EmailTemplate(models.Model):
    CATEGORY_CHOICES = [
        ('welcome', 'Welcome Email'),
        ('promotional', 'Promotional Email'),
        ('newsletter', 'Newsletter'),
        ('product_announcement', 'Product Announcement'),
        ('event_invitation', 'Event Invitation'),
        ('customer_followup', 'Customer Follow-up'),
        ('discount_offer', 'Discount Offer'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='promotional')
    title = models.CharField(max_length=200)
    content = models.TextField()
    html_template = models.TextField(blank=True)
    subject_template = models.CharField(max_length=200, default='Your subject here')
    preview_text = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    times_used = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Email Template'
        verbose_name_plural = 'Email Templates'

    def __str__(self):
        return f"{self.name} ({self.category})"
