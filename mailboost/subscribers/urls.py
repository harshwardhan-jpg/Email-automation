from django.urls import path
from . import views

urlpatterns = [
    path('', views.subscriber_list, name='subscriber_list'),
    path('add/', views.subscriber_add, name='subscriber_add'),
    path('<int:pk>/edit/', views.subscriber_edit, name='subscriber_edit'),
    path('<int:pk>/delete/', views.subscriber_delete, name='subscriber_delete'),
    path('lists/', views.contact_list, name='contact_list'),
    path('lists/add/', views.contact_list_add, name='contact_list_add'),
    path('lists/<int:pk>/edit/', views.contact_list_edit, name='contact_list_edit'),
    path('lists/<int:pk>/delete/', views.contact_list_delete, name='contact_list_delete'),
]