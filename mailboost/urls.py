"""
URL configuration for mailboost project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('accounts/', include('accounts.urls')),
    path('subscribers/', include('subscribers.urls')),
    path('campaigns/', include('campaigns.urls')),
    path('templates/', include('templates_manager.urls')),
    path('automation/', include('automation.urls')),
    path('analytics/', include('analytics.urls')),
    path('reports/', include('reports.urls')),
    path('notifications/', include('notifications.urls')),
]
