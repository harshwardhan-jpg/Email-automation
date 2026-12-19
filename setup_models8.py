import os

root = r'C:\Users\harshwardhan\Documents\emailauto\mailboost'

# notifications/models.py
with open(os.path.join(root, 'notifications', 'models.py'), 'w') as f:
    f.write("from django.db import models\n")
    f.write("from django.contrib.auth.models import User\n")
    f.write("from django.contrib.contenttypes.models import ContentType\n")
    f.write("from django.contrib.contenttypes.fields import GenericForeignKey\n\n")
    f.write('class Notification(models.Model):\n')
    f.write("    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')\n")
    f.write("    title = models.CharField(max_length=200)\n")
    f.write("    message = models.TextField()\n")
    f.write("    notification_type = models.CharField(max_length=50, default='info')\n")
    f.write("    link = models.CharField(max_length=200, blank=True)\n")
    f.write("    is_read = models.BooleanField(default=False)\n")
    f.write("    created_at = models.DateTimeField(auto_now_add=True)\n")
    f.write("    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null=True, blank=True)\n")
    f.write("    object_id = models.PositiveIntegerField(null=True, blank=True)\n")
    f.write("    content_object = GenericForeignKey('content_type', 'object_id')\n\n")
    f.write('    class Meta:\n')
    f.write("        verbose_name = 'Notification'\n")
    f.write("        verbose_name_plural = 'Notifications'\n")
    f.write("        ordering = ['-created_at']\n\n")
    f.write('    def __str__(self):\n')
    f.write("        return f\"{self.title} - {self.user.username}\"\n")

print('notifications/models.py created')