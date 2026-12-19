from django.urls import path
from . import views

urlpatterns = [
    path('', views.automation_list, name='automation_list'),
    path('add/', views.automation_add, name='automation_add'),
    path('<int:pk>/edit/', views.automation_edit, name='automation_edit'),
    path('<int:pk>/delete/', views.automation_delete, name='automation_delete'),
]