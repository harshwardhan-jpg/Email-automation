from django.urls import path
from . import views

urlpatterns = [
    path('', views.campaign_list, name='campaign_list'),
    path('add/', views.campaign_add, name='campaign_add'),
    path('<int:pk>/edit/', views.campaign_edit, name='campaign_edit'),
    path('<int:pk>/delete/', views.campaign_delete, name='campaign_delete'),
    path('<int:pk>/detail/', views.campaign_detail, name='campaign_detail'),
    path('<int:pk>/duplicate/', views.campaign_duplicate, name='campaign_duplicate'),
    path('<int:pk>/send-test/', views.campaign_send_test, name='campaign_send_test'),
    path('<int:pk>/send/', views.campaign_send, name='campaign_send'),
]