from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags


def home(request):
    """Landing page."""
    return render(request, 'accounts/landing.html')


def register(request):
    """User registration."""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        user_type = request.POST.get('user_type', 'user')
        
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'accounts/register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'accounts/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return render(request, 'accounts/register.html')
        
        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        
        from .models import UserProfile
        UserProfile.objects.create(user=user, user_type=user_type)
        
        login(request, user)
        messages.success(request, 'Account created successfully!')
        return redirect('dashboard')
    
    return render(request, 'accounts/register.html')


def user_login(request):
    """User login."""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'accounts/login.html')


def user_logout(request):
    """User logout."""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')


@login_required
def profile(request):
    """User profile management."""
    return render(request, 'accounts/profile.html')


@login_required
def dashboard(request):
    """User dashboard."""
    from subscribers.models import Subscriber, ContactList
    from campaigns.models import Campaign
    
    total_campaigns = Campaign.objects.filter(user=request.user).count()
    active_campaigns = Campaign.objects.filter(user=request.user, status='sent').count()
    total_subscribers = Subscriber.objects.filter(user=request.user).count()
    total_lists = ContactList.objects.filter(user=request.user).count()
    
    context = {
        'total_campaigns': total_campaigns,
        'active_campaigns': active_campaigns,
        'total_subscribers': total_subscribers,
        'total_lists': total_lists,
    }
    return render(request, 'dashboard/dashboard.html', context)


@login_required
def settings_view(request):
    """User settings."""
    return render(request, 'accounts/settings.html')