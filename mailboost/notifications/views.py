from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Notification


@login_required
def notifications_view(request):
    """Display user notifications."""
    notifications = Notification.objects.filter(user=request.user, is_read=False)
    read_notifications = Notification.objects.filter(user=request.user, is_read=True)
    
    context = {
        'unread_count': notifications.count(),
        'notifications': notifications[:10],
        'read_notifications': read_notifications[:10],
    }
    return render(request, 'notifications/list.html', context)


@login_required
def mark_as_read(request, notification_id):
    """Mark a notification as read."""
    notification = get_object_or_404(Notification, pk=notification_id, user=request.user)
    notification.is_read = True
    notification.save()
    return JsonResponse({'status': 'success'})