from django.db import models
from django.contrib.auth.models import User

class AutomationWorkflow(models.Model):
    TRIGGER_CHOICES = [
        ('welcome', 'Welcome Email'),
        ('new_subscriber', 'New Subscriber Follow-up'),
        ('birthday', 'Birthday Email'),
        ('promotional', 'Promotional Follow-up'),
        ('inactive', 'Inactive Subscriber Reminder'),
    ]

    STATUS_CHOICES = [
        ('active', 'Active'),
        ('paused', 'Paused'),
        ('draft', 'Draft'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    trigger_type = models.CharField(max_length=30, choices=TRIGGER_CHOICES, default='welcome')
    email_template = models.ForeignKey('templates_manager.EmailTemplate', on_delete=models.SET_NULL, null=True, blank=True)
    delay_duration = models.IntegerField(help_text='Delay in minutes')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    times_triggered = models.IntegerField(default=0)
    times_completed = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Automation Workflow'
        verbose_name_plural = 'Automation Workflows'

    def __str__(self):
        return f"{self.name} - {self.status}"


class AutomationExecution(models.Model):
    workflow = models.ForeignKey(AutomationWorkflow, on_delete=models.CASCADE, related_name='executions')
    subscriber = models.ForeignKey('subscribers.Subscriber', on_delete=models.CASCADE)
    triggered_at = models.DateTimeField(auto_now_add=True)
    email_sent = models.BooleanField(default=False)
    sent_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, default='pending')

    class Meta:
        verbose_name = 'Automation Execution'
        verbose_name_plural = 'Automation Executions'

    def __str__(self):
        return f"{self.workflow.name} - {self.subscriber.email}"
