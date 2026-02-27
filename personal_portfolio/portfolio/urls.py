from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    # ── Public Pages ──
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects_list, name='projects'),
    path('projects/<int:pk>/', views.project_detail, name='project_detail'),
    path('resume/', views.resume_view, name='resume'),
    path('contact/', views.contact, name='contact'),

    # ── Authentication ──
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # ── Dashboard ──
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/profile/edit/', views.edit_profile, name='edit_profile'),
    path('dashboard/profile/title/update/', views.update_professional_title, name='update_professional_title'),

    # Skills
    path('dashboard/skill/add/', views.add_skill, name='add_skill'),
    path('dashboard/skill/<int:pk>/edit/', views.edit_skill, name='edit_skill'),
    path('dashboard/skill/<int:pk>/delete/', views.delete_skill, name='delete_skill'),

    # Experience
    path('dashboard/experience/add/', views.add_experience, name='add_experience'),
    path('dashboard/experience/<int:pk>/edit/', views.edit_experience, name='edit_experience'),
    path('dashboard/experience/<int:pk>/delete/', views.delete_experience, name='delete_experience'),

    # Education
    path('dashboard/education/add/', views.add_education, name='add_education'),
    path('dashboard/education/<int:pk>/edit/', views.edit_education, name='edit_education'),
    path('dashboard/education/<int:pk>/delete/', views.delete_education, name='delete_education'),

    # Projects
    path('dashboard/project/add/', views.add_project, name='add_project'),
    path('dashboard/project/<int:pk>/edit/', views.edit_project, name='edit_project'),
    path('dashboard/project/<int:pk>/delete/', views.delete_project, name='delete_project'),

    # Certificates
    path('dashboard/certificate/add/', views.add_certificate, name='add_certificate'),
    path('dashboard/certificate/<int:pk>/edit/', views.edit_certificate, name='edit_certificate'),
    path('dashboard/certificate/<int:pk>/delete/', views.delete_certificate, name='delete_certificate'),

    # Social Links
    path('dashboard/social/add/', views.add_social, name='add_social'),
    path('dashboard/social/<int:pk>/edit/', views.edit_social, name='edit_social'),
    path('dashboard/social/<int:pk>/delete/', views.delete_social, name='delete_social'),

    # Messages
    path('dashboard/messages/', views.view_messages, name='view_messages'),
    path('dashboard/messages/<int:pk>/', views.message_detail, name='message_detail'),
    path('dashboard/messages/<int:pk>/delete/', views.delete_message, name='delete_message'),
]
