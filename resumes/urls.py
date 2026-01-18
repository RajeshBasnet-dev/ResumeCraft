from django.urls import path
from . import views

app_name = 'resumes'

urlpatterns = [
    path('', views.ResumeListView.as_view(), name='list'),
    path('create/', views.ResumeCreateView.as_view(), name='create'),
    path('<slug:slug>/', views.ResumeDetailView.as_view(), name='detail'),
    path('<slug:slug>/edit/', views.ResumeUpdateView.as_view(), name='update'),
    path('<slug:slug>/delete/', views.ResumeDeleteView.as_view(), name='delete'),
    path('<slug:slug>/preview/', views.ResumePreviewView.as_view(), name='preview'),
    path('<slug:slug>/export/', views.ResumeExportView.as_view(), name='export'),
]