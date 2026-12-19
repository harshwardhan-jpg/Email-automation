import os

root = r'C:\Users\harshwardhan\Documents\emailauto\mailboost'

# templates_manager/models.py
with open(os.path.join(root, 'templates_manager', 'models.py'), 'w') as f:
    f.write("from django.db import models\n")
    f.write("from django.contrib.auth.models import User\n\n")
    f.write('class EmailTemplate(models.Model):\n')
    f.write('    CATEGORY_CHOICES = [\n')
    f.write("        ('welcome', 'Welcome Email'),\n")
    f.write("        ('promotional', 'Promotional Email'),\n")
    f.write("        ('newsletter', 'Newsletter'),\n")
    f.write("        ('product_announcement', 'Product Announcement'),\n")
    f.write("        ('event_invitation', 'Event Invitation'),\n")
    f.write("        ('customer_followup', 'Customer Follow-up'),\n")
    f.write("        ('discount_offer', 'Discount Offer'),\n")
    f.write("    ]\n\n")
    f.write("    user = models.ForeignKey(User, on_delete=models.CASCADE)\n")
    f.write("    name = models.CharField(max_length=200)\n")
    f.write("    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='promotional')\n")
    f.write("    title = models.CharField(max_length=200)\n")
    f.write("    content = models.TextField()\n")
    f.write("    html_template = models.TextField(blank=True)\n")
    f.write("    subject_template = models.CharField(max_length=200, default='Your subject here')\n")
    f.write("    preview_text = models.CharField(max_length=200, blank=True)\n")
    f.write("    is_active = models.BooleanField(default=True)\n")
    f.write("    times_used = models.IntegerField(default=0)\n")
    f.write("    created_at = models.DateTimeField(auto_now_add=True)\n")
    f.write("    updated_at = models.DateTimeField(auto_now=True)\n\n")
    f.write('    class Meta:\n')
    f.write("        verbose_name = 'Email Template'\n")
    f.write("        verbose_name_plural = 'Email Templates'\n\n")
    f.write('    def __str__(self):\n')
    f.write("        return f\"{self.name} ({self.category})\"\n")

print('templates_manager/models.py created')