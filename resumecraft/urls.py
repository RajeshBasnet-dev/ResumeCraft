"""
URL configuration for resumecraft project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='landing_saaS.html'), name='home'),
    path('features/', TemplateView.as_view(template_name='features.html'), name='features'),
    path('templates/', TemplateView.as_view(template_name='templates.html'), name='templates'),
    path('examples/', TemplateView.as_view(template_name='examples.html'), name='examples'),
    path('pricing/', TemplateView.as_view(template_name='pricing.html'), name='pricing'),
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),
    path('contact/', TemplateView.as_view(template_name='contact.html'), name='contact'),
    
    # Auth URLs
    path('accounts/', include('django.contrib.auth.urls')),
    
    # App URLs
    path('', include('core.urls')),
    path('resumes/', include('resumes.urls')),
    path('portfolio/', include('portfolio.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)