from django.contrib import admin
from .models import (
    Resume, ProfileSection, SummarySection, SkillCategory, Skill,
    Experience, Education, Project, Certification
)


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'created_at', 'updated_at', 'is_active']
    list_filter = ['is_active', 'created_at', 'updated_at']
    search_fields = ['title', 'user__username', 'user__email']
    readonly_fields = ['created_at', 'updated_at']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(ProfileSection)
class ProfileSectionAdmin(admin.ModelAdmin):
    list_display = ['resume', 'first_name', 'last_name', 'email']
    search_fields = ['first_name', 'last_name', 'email', 'resume__title']


@admin.register(SummarySection)
class SummarySectionAdmin(admin.ModelAdmin):
    list_display = ['resume']
    search_fields = ['resume__title']


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'resume', 'order']
    list_filter = ['resume']
    ordering = ['resume', 'order']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'order']
    list_filter = ['category__resume', 'proficiency']
    ordering = ['category__resume', 'category', 'order']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['position', 'company', 'resume', 'start_date', 'end_date']
    list_filter = ['resume', 'is_current']
    search_fields = ['position', 'company', 'resume__title']
    ordering = ['-start_date']


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['degree', 'institution', 'resume', 'start_date', 'end_date']
    list_filter = ['resume']
    search_fields = ['degree', 'institution', 'resume__title']
    ordering = ['-start_date']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'resume', 'start_date', 'end_date']
    list_filter = ['resume', 'is_ongoing']
    search_fields = ['name', 'technologies', 'resume__title']
    ordering = ['-start_date']


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ['name', 'issuing_organization', 'resume', 'issue_date']
    list_filter = ['resume', 'issuing_organization']
    search_fields = ['name', 'issuing_organization', 'resume__title']
    ordering = ['-issue_date']
