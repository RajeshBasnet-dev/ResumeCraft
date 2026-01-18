from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Portfolio(models.Model):
    """User portfolio settings"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='portfolio')
    is_public = models.BooleanField(default=True)
    custom_domain = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    theme = models.CharField(max_length=50, default='default')
    show_email = models.BooleanField(default=True)
    show_phone = models.BooleanField(default=True)
    show_location = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    view_count = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return f"Portfolio for {self.user.username}"
    
    def get_absolute_url(self):
        return reverse('portfolio:view', kwargs={'username': self.user.username})
    
    @property
    def get_full_name(self):
        return f"{self.user.first_name} {self.user.last_name}".strip() or self.user.username


class PortfolioProject(models.Model):
    """Projects specifically for portfolio display"""
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name='portfolio_projects')
    title = models.CharField(max_length=200)
    description = models.TextField()
    technologies = models.CharField(max_length=300, blank=True)
    url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    image = models.ImageField(upload_to='portfolio/projects/', blank=True)
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-is_featured', 'order']
        
    def __str__(self):
        return self.title


class PortfolioExperience(models.Model):
    """Experience for portfolio (can be different from resume)"""
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name='portfolio_experiences')
    company = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    location = models.CharField(max_length=100, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['-start_date']
        
    def __str__(self):
        return f"{self.position} at {self.company}"
    
    @property
    def duration(self):
        if self.is_current:
            return f"{self.start_date.strftime('%b %Y')} - Present"
        return f"{self.start_date.strftime('%b %Y')} - {self.end_date.strftime('%b %Y')}"


class PortfolioSkillCategory(models.Model):
    """Skill categories for portfolio"""
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name='portfolio_skill_categories')
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = 'Portfolio Skill Category'
        verbose_name_plural = 'Portfolio Skill Categories'
    
    def __str__(self):
        return f"{self.name} - {self.portfolio.user.username}"


class PortfolioSkill(models.Model):
    """Skills for portfolio display"""
    category = models.ForeignKey(PortfolioSkillCategory, on_delete=models.CASCADE, related_name='portfolio_skills')
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(choices=[(i, i) for i in range(1, 6)], default=3)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        
    def __str__(self):
        return self.name
