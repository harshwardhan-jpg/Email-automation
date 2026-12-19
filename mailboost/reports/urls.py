from django.urls import path
from . import views

urlpatterns = [
    path('generate/', views.report_generate, name='report_generate'),
]