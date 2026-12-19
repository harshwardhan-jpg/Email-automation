from django.db import models
from django.contrib.auth.models import User

class CampaignAnalytics(models.Model):
    campaign = models.ForeignKey('campaigns.Campaign', on_delete=models.CASCADE, related_name='analytics')
    date = models.DateField()
    emails_sent = models.IntegerField(default=0)
    emails_delivered = models.IntegerField(default=0)
    emails_opened = models.IntegerField(default=0)
    unique_clicks = models.IntegerField(default=0)
    total_clicks = models.IntegerField(default=0)
    bounces = models.IntegerField(default=0)
    unsubscribes = models.IntegerField(default=0)
    delivery_rate = models.FloatField(default=0.0)
    open_rate = models.FloatField(default=0.0)
    click_rate = models.FloatField(default=0.0)
    click_to_open_rate = models.FloatField(default=0.0)
    bounce_rate = models.FloatField(default=0.0)
    unsubscribe_rate = models.FloatField(default=0.0)

    class Meta:
        verbose_name = 'Campaign Analytics'
        verbose_name_plural = 'Campaign Analytics'
        unique_together = ['campaign', 'date']

    def __str__(self):
        return f"{self.campaign.name} - {self.date}"


class SubscriberGrowth(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    new_subscribers = models.IntegerField(default=0)
    total_subscribers = models.IntegerField(default=0)
    unsubscribed = models.IntegerField(default=0)
    bounced = models.IntegerField(default=0)

    class Meta:
        verbose_name = 'Subscriber Growth'
        verbose_name_plural = 'Subscriber Growth'

    def __str__(self):
        return f"{self.user.username} - {self.date}"
