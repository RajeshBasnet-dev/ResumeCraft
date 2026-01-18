from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from .models import Portfolio


class PortfolioView(TemplateView):
    template_name = 'portfolio/view_enhanced.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        username = kwargs['username']
        user = get_object_or_404(User, username=username)
        
        try:
            portfolio = user.portfolio
            if not portfolio.is_public:
                context['portfolio_not_found'] = True
                return context
            
            # Increment view count
            portfolio.view_count += 1
            portfolio.save(update_fields=['view_count'])
            
            context['portfolio'] = portfolio
            context['user_profile'] = user
        except Portfolio.DoesNotExist:
            context['portfolio_not_found'] = True
            
        return context


class PortfolioSettingsView(LoginRequiredMixin, UpdateView):
    model = Portfolio
    template_name = 'portfolio/settings.html'
    fields = ['is_public', 'bio', 'theme', 'show_email', 'show_phone', 'show_location']
    success_url = reverse_lazy('portfolio:settings')
    
    def get_object(self, queryset=None):
        # Get or create portfolio for user
        portfolio, created = Portfolio.objects.get_or_create(
            user=self.request.user,
            defaults={
                'bio': '',
                'theme': 'default',
                'is_public': True
            }
        )
        return portfolio
