from django.contrib import admin
from .models import Portfolio, PortfolioProject, PortfolioExperience, PortfolioSkillCategory, PortfolioSkill


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ['user', 'is_public', 'theme', 'view_count', 'created_at']
    list_filter = ['is_public', 'theme', 'created_at']
    search_fields = ['user__username', 'user__email', 'bio']
    readonly_fields = ['created_at', 'updated_at', 'view_count']


@admin.register(PortfolioProject)
class PortfolioProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'portfolio', 'is_featured', 'order']
    list_filter = ['is_featured', 'portfolio__user']
    search_fields = ['title', 'description', 'technologies']


@admin.register(PortfolioExperience)
class PortfolioExperienceAdmin(admin.ModelAdmin):
    list_display = ['position', 'company', 'portfolio', 'start_date', 'end_date']
    list_filter = ['portfolio__user', 'is_current']
    search_fields = ['position', 'company', 'description']


@admin.register(PortfolioSkillCategory)
class PortfolioSkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'portfolio', 'order']
    list_filter = ['portfolio__user']


@admin.register(PortfolioSkill)
class PortfolioSkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'order']
    list_filter = ['proficiency', 'category__portfolio__user']
