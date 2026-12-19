from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def analytics_dashboard(request):
    """Campaign analytics dashboard."""
    from campaigns.models import Campaign
    from analytics.models import CampaignAnalytics, SubscriberGrowth
    
    campaigns = Campaign.objects.filter(user=request.user)
    
    context = {
        'campaigns': campaigns,
    }
    return render(request, 'analytics/dashboard.html', context)


@login_required
def analytics_detail(request, pk):
    """Campaign analytics detail."""
    from analytics.models import CampaignAnalytics
    analytics = CampaignAnalytics.objects.filter(campaign_id=pk).order_by('-date')[:5]
    return render(request, 'analytics/detail.html', {'analytics': analytics})