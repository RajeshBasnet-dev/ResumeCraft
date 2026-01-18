from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.http import HttpResponse
from django.template.loader import get_template
# from weasyprint import HTML  # Temporarily disabled due to Windows compatibility
from .models import Resume, ProfileSection, SummarySection, SkillCategory, Skill, Experience, Education, Project, Certification


class ResumeListView(LoginRequiredMixin, ListView):
    model = Resume
    template_name = 'resumes/list_saaS.html'
    context_object_name = 'resumes'
    paginate_by = 10
    
    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)


class ResumeDetailView(LoginRequiredMixin, DetailView):
    model = Resume
    template_name = 'resumes/detail.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)


class ResumeCreateView(LoginRequiredMixin, CreateView):
    model = Resume
    template_name = 'resumes/form.html'
    fields = ['title', 'template']
    success_url = reverse_lazy('resumes:list')
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        response = super().form_valid(form)
        
        # Create default sections
        ProfileSection.objects.create(resume=self.object)
        SummarySection.objects.create(resume=self.object, content='')
        
        return response


class ResumeUpdateView(LoginRequiredMixin, UpdateView):
    model = Resume
    template_name = 'resumes/form.html'
    fields = ['title', 'template', 'is_active']
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('resumes:list')
    
    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)


class ResumeDeleteView(LoginRequiredMixin, DeleteView):
    model = Resume
    template_name = 'resumes/confirm_delete.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('resumes:list')
    
    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)


class ResumePreviewView(LoginRequiredMixin, DetailView):
    model = Resume
    template_name = 'resumes/preview.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)


class ResumeExportView(LoginRequiredMixin, DetailView):
    model = Resume
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)
    
    def get(self, request, *args, **kwargs):
        resume = self.get_object()
        # Temporary HTML export instead of PDF
        template = get_template('resumes/pdf_template.html')
        html = template.render({'resume': resume})
        
        response = HttpResponse(html, content_type='text/html')
        response['Content-Disposition'] = f'attachment; filename="{resume.title}.html"'
        
        return response
