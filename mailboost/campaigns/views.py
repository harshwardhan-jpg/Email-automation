from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Campaign, CampaignRecipient
from .forms import CampaignForm


@login_required
def campaign_list(request):
    """List all campaigns."""
    campaigns = Campaign.objects.filter(user=request.user)
    
    search = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    
    if search:
        campaigns = campaigns.filter(
            Q(name__icontains=search) | Q(subject__icontains=search)
        )
    
    if status_filter:
        campaigns = campaigns.filter(status=status_filter)
    
    paginator = Paginator(campaigns, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search': search,
        'status_filter': status_filter,
    }
    return render(request, 'campaigns/list.html', context)


@login_required
def campaign_add(request):
    """Create a new campaign."""
    if request.method == 'POST':
        form = CampaignForm(request.POST, user=request.user)
        if form.is_valid():
            campaign = form.save(commit=False)
            campaign.user = request.user
            campaign.save()
            messages.success(request, 'Campaign created successfully!')
            return redirect('campaign_list')
    else:
        form = CampaignForm(user=request.user)
    
    return render(request, 'campaigns/add.html', {'form': form})


@login_required
def campaign_edit(request, pk):
    """Edit a campaign."""
    campaign = get_object_or_404(Campaign, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = CampaignForm(request.POST, instance=campaign, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Campaign updated successfully!')
            return redirect('campaign_list')
    else:
        form = CampaignForm(instance=campaign, user=request.user)
    
    return render(request, 'campaigns/edit.html', {'form': form, 'campaign': campaign})


@login_required
def campaign_delete(request, pk):
    """Delete a campaign."""
    campaign = get_object_or_404(Campaign, pk=pk, user=request.user)
    campaign.delete()
    messages.success(request, 'Campaign deleted successfully!')
    return redirect('campaign_list')


@login_required
def campaign_detail(request, pk):
    """View campaign details."""
    campaign = get_object_or_404(Campaign, pk=pk, user=request.user)
    recipients = campaign.recipients.all()
    
    context = {
        'campaign': campaign,
        'recipients': recipients,
    }
    return render(request, 'campaigns/detail.html', context)


@login_required
def campaign_duplicate(request, pk):
    """Duplicate a campaign."""
    campaign = get_object_or_404(Campaign, pk=pk, user=request.user)
    campaign.pk = None
    campaign.name = f"{campaign.name} (Copy)"
    campaign.status = 'draft'
    campaign.save()
    messages.success(request, 'Campaign duplicated successfully!')
    return redirect('campaign_list')


@login_required
def campaign_send_test(request, pk):
    """Send a test email."""
    campaign = get_object_or_404(Campaign, pk=pk, user=request.user)
    messages.info(request, 'Test email would be sent here (SMTP integration)')
    return redirect('campaign_detail', pk=pk)


@login_required
def campaign_send(request, pk):
    """Send a campaign immediately."""
    campaign = get_object_or_404(Campaign, pk=pk, user=request.user)
    campaign.status = 'sending'
    campaign.save()
    messages.success(request, 'Campaign is being sent!')
    return redirect('campaign_list')