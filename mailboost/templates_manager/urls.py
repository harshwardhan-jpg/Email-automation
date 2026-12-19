from django.urls import path
from . import views

urlpatterns = [
    path('', views.template_list, name='template_list'),
    path('add/', views.template_add, name='template_add'),
    path('<int:pk>/edit/', views.template_edit, name='template_edit'),
    path('<int:pk>/delete/', views.template_delete, name='template_delete'),
    path('<int:pk>/preview/', views.template_preview, name='template_preview'),
]