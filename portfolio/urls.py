from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('<str:username>/', views.PortfolioView.as_view(), name='view'),
    path('settings/', views.PortfolioSettingsView.as_view(), name='settings'),
]