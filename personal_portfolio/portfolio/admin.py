from django.contrib import admin
from .models import (
    Profile, Skill, Experience, Education,
    Project, Certificate, ContactMessage, SocialLink
)


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1


class ExperienceInline(admin.StackedInline):
    model = Experience
    extra = 0


class EducationInline(admin.StackedInline):
    model = Education
    extra = 0


class ProjectInline(admin.StackedInline):
    model = Project
    extra = 0


class CertificateInline(admin.StackedInline):
    model = Certificate
    extra = 0


class SocialLinkInline(admin.TabularInline):
    model = SocialLink
    extra = 1


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'professional_title', 'email', 'location', 'updated_at')
    search_fields = ('full_name', 'email', 'professional_title')
    inlines = [SkillInline, ExperienceInline, EducationInline, ProjectInline, CertificateInline, SocialLinkInline]


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'category', 'proficiency', 'profile', 'order')
    list_filter = ('level', 'category')
    search_fields = ('name',)
    list_editable = ('order', 'proficiency')


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('job_title', 'company', 'start_date', 'end_date', 'is_current', 'profile')
    list_filter = ('is_current',)
    search_fields = ('job_title', 'company')


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'field_of_study', 'institution', 'start_date', 'end_date', 'profile')
    search_fields = ('degree', 'institution', 'field_of_study')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'is_featured', 'profile', 'order')
    list_filter = ('status', 'is_featured')
    search_fields = ('title', 'technologies')
    list_editable = ('order', 'is_featured')


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('title', 'issuing_organization', 'issue_date', 'profile')
    search_fields = ('title', 'issuing_organization')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'email', 'subject')
    list_editable = ('status',)
    readonly_fields = ('ip_address', 'created_at')


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('platform', 'url', 'profile', 'order')
    list_filter = ('platform',)
    list_editable = ('order',)
