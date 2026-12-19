from django.urls import path
from . import views

urlpatterns = [
    path('', views.analytics_dashboard, name='analytics_dashboard'),
    path('<int:pk>/', views.analytics_detail, name='analytics_detail'),
]