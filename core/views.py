from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from resumes.models import Resume


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard_saaS.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_resumes = Resume.objects.filter(user=self.request.user)
        context['resumes'] = user_resumes
        context['resume_count'] = user_resumes.count()
        return context