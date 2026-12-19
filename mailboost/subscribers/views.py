from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from .models import Subscriber, ContactList
from .forms import SubscriberForm, ContactListForm, SubscriberImportForm


@login_required
def subscriber_list(request):
    """List all subscribers."""
    subscribers = Subscriber.objects.filter(user=request.user)
    
    search = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    
    if search:
        subscribers = subscribers.filter(
            Q(full_name__icontains=search) | Q(email__icontains=search)
        )
    
    if status_filter:
        subscribers = subscribers.filter(subscription_status=status_filter)
    
    paginator = Paginator(subscribers, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search': search,
        'status_filter': status_filter,
    }
    return render(request, 'subscribers/list.html', context)


@login_required
def subscriber_add(request):
    """Add a new subscriber."""
    if request.method == 'POST':
        form = SubscriberForm(request.POST)
        if form.is_valid():
            subscriber = form.save(commit=False)
            subscriber.user = request.user
            subscriber.save()
            messages.success(request, 'Subscriber added successfully!')
            return redirect('subscriber_list')
    else:
        form = SubscriberForm()
    
    return render(request, 'subscribers/add.html', {'form': form})


@login_required
def subscriber_edit(request, pk):
    """Edit a subscriber."""
    subscriber = get_object_or_404(Subscriber, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = SubscriberForm(request.POST, instance=subscriber)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subscriber updated successfully!')
            return redirect('subscriber_list')
    else:
        form = SubscriberForm(instance=subscriber)
    
    return render(request, 'subscribers/edit.html', {'form': form, 'subscriber': subscriber})


@login_required
def subscriber_delete(request, pk):
    """Delete a subscriber."""
    subscriber = get_object_or_404(Subscriber, pk=pk, user=request.user)
    subscriber.delete()
    messages.success(request, 'Subscriber deleted successfully!')
    return redirect('subscriber_list')


@login_required
def contact_list(request):
    """List all contact lists."""
    lists = ContactList.objects.filter(user=request.user)
    return render(request, 'contacts/list.html', {'lists': lists})


@login_required
def contact_list_add(request):
    """Add a new contact list."""
    if request.method == 'POST':
        form = ContactListForm(request.POST)
        if form.is_valid():
            contact_list = form.save(commit=False)
            contact_list.user = request.user
            contact_list.save()
            messages.success(request, 'Contact list created successfully!')
            return redirect('contact_list')
    else:
        form = ContactListForm()
    
    return render(request, 'contacts/add.html', {'form': form})


@login_required
def contact_list_edit(request, pk):
    """Edit a contact list."""
    contact_list = get_object_or_404(ContactList, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = ContactListForm(request.POST, instance=contact_list)
        if form.is_valid():
            form.save()
            messages.success(request, 'Contact list updated successfully!')
            return redirect('contact_list')
    else:
        form = ContactListForm(instance=contact_list)
    
    return render(request, 'contacts/edit.html', {'form': form, 'contact_list': contact_list})


@login_required
def contact_list_delete(request, pk):
    """Delete a contact list."""
    contact_list = get_object_or_404(ContactList, pk=pk, user=request.user)
    contact_list.delete()
    messages.success(request, 'Contact list deleted successfully!')
    return redirect('contact_list')