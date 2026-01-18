from django.urls import path
from . import views
from .register import RegisterView

app_name = 'core'

urlpatterns = [
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('register/', RegisterView.as_view(), name='register'),
]