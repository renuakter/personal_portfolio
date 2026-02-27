from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import (
    Profile, Skill, Experience, Education,
    Project, Certificate, ContactMessage, SocialLink
)
from .forms import (
    RegistrationForm, LoginForm, ContactForm, ProfileForm,
    SkillForm, ExperienceForm, EducationForm, ProjectForm,
    CertificateForm, SocialLinkForm
)


# ──────────────────────────────────────────────
#  Helpers
# ──────────────────────────────────────────────
def _get_profile(request=None):
    """Get profile for current user when available, otherwise fallback."""
    if request is not None and request.user.is_authenticated:
        user_profile = Profile.objects.filter(user=request.user).first()
        if user_profile:
            return user_profile
    return Profile.objects.order_by('-updated_at', '-id').first()


def _build_hero_titles(profile):
    """Build typing titles from profile fields."""
    if not profile:
        return ['Full-Stack Developer', 'UI/UX Enthusiast', 'Problem Solver', 'Creative Thinker']

    titles = []
    main_title = (profile.professional_title or '').strip()
    if main_title:
        titles.append(main_title)

    extras_raw = (profile.hero_titles or '').replace('\n', ',')
    extras = [item.strip() for item in extras_raw.split(',') if item.strip()]
    for item in extras:
        if item not in titles:
            titles.append(item)

    if not titles:
        return ['Full-Stack Developer', 'UI/UX Enthusiast', 'Problem Solver', 'Creative Thinker']
    return titles


def _get_portfolio_context(request=None):
    """Common context for public-facing pages."""
    profile = _get_profile(request)
    if not profile:
        return {
            'profile': None,
            'hero_titles': _build_hero_titles(None),
        }
    return {
        'profile': profile,
        'hero_titles': _build_hero_titles(profile),
        'skills': profile.skills.all(),
        'experiences': profile.experiences.all(),
        'educations': profile.educations.all(),
        'projects': profile.projects.all(),
        'certificates': profile.certificates.all(),
        'social_links': profile.social_links.all(),
    }


# ──────────────────────────────────────────────
#  Public Pages
# ──────────────────────────────────────────────
def home(request):
    context = _get_portfolio_context(request)
    if context.get('profile'):
        context['featured_projects'] = context['profile'].projects.filter(is_featured=True)[:3]
    else:
        context['featured_projects'] = Project.objects.none()
    return render(request, 'portfolio/home.html', context)


def about(request):
    context = _get_portfolio_context(request)
    return render(request, 'portfolio/about.html', context)


def projects_list(request):
    context = _get_portfolio_context(request)
    category = request.GET.get('category', '')
    if category:
        context['projects'] = context.get('projects', Project.objects.none()).filter(
            technologies__icontains=category
        )
    context['current_category'] = category
    return render(request, 'portfolio/projects.html', context)


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    context = _get_portfolio_context(request)
    context['project'] = project
    return render(request, 'portfolio/project_detail.html', context)


def resume_view(request):
    context = _get_portfolio_context(request)
    return render(request, 'portfolio/resume.html', context)


def contact(request):
    context = _get_portfolio_context(request)
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
            msg.ip_address = x_forwarded.split(',')[0] if x_forwarded else request.META.get('REMOTE_ADDR')
            msg.save()
            messages.success(request, 'Thank you! Your message has been sent successfully.')
            return redirect('portfolio:contact')
    else:
        form = ContactForm()
    context['form'] = form
    return render(request, 'portfolio/contact.html', context)


# ──────────────────────────────────────────────
#  Authentication
# ──────────────────────────────────────────────
def register_view(request):
    if request.user.is_authenticated:
        return redirect('portfolio:dashboard')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, full_name=user.username, email=user.email)
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome to your portfolio.')
            return redirect('portfolio:dashboard')
    else:
        form = RegistrationForm()
    return render(request, 'portfolio/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('portfolio:dashboard')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next', 'portfolio:dashboard')
            return redirect(next_url)
    else:
        form = LoginForm()
    return render(request, 'portfolio/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('portfolio:home')


# ──────────────────────────────────────────────
#  Dashboard (Admin CRUD)
# ──────────────────────────────────────────────
@login_required(login_url='portfolio:login')
def dashboard(request):
    profile = Profile.objects.filter(user=request.user).first()
    if not profile:
        profile = Profile.objects.create(user=request.user, full_name=request.user.username, email=request.user.email)
    context = {
        'profile': profile,
        'skills': profile.skills.all(),
        'experiences': profile.experiences.all(),
        'educations': profile.educations.all(),
        'projects': profile.projects.all(),
        'certificates': profile.certificates.all(),
        'social_links': profile.social_links.all(),
        'messages_list': ContactMessage.objects.all().order_by('-created_at')[:10],
        'stats': {
            'skills_count': profile.skills.count(),
            'projects_count': profile.projects.count(),
            'experience_count': profile.experiences.count(),
            'messages_count': ContactMessage.objects.filter(status='new').count(),
        },
    }
    return render(request, 'portfolio/dashboard/dashboard.html', context)


# ── Profile ──
@login_required(login_url='portfolio:login')
def edit_profile(request):
    profile = get_object_or_404(Profile, user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('portfolio:dashboard')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'portfolio/dashboard/edit_profile.html', {'form': form, 'profile': profile})


@login_required(login_url='portfolio:login')
def update_professional_title(request):
    if request.method == 'POST':
        profile = get_object_or_404(Profile, user=request.user)
        profile.professional_title = (request.POST.get('professional_title') or '').strip()
        profile.hero_titles = (request.POST.get('hero_titles') or '').strip()
        profile.email = (request.POST.get('email') or '').strip()
        profile.phone = (request.POST.get('phone') or '').strip()
        profile.location = (request.POST.get('location') or '').strip()
        profile.save()
        messages.success(request, 'Profile info updated successfully!')
    return redirect('portfolio:dashboard')


# ── Generic CRUD helpers ──
def _dashboard_add(request, FormClass, template, redirect_name, model_name):
    profile = get_object_or_404(Profile, user=request.user)
    if request.method == 'POST':
        form = FormClass(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.profile = profile
            obj.save()
            messages.success(request, f'{model_name} added successfully!')
            return redirect(redirect_name)
    else:
        form = FormClass()
    return render(request, template, {'form': form, 'profile': profile, 'model_name': model_name})


def _dashboard_edit(request, pk, ModelClass, FormClass, template, redirect_name, model_name):
    obj = get_object_or_404(ModelClass, pk=pk, profile__user=request.user)
    if request.method == 'POST':
        form = FormClass(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, f'{model_name} updated successfully!')
            return redirect(redirect_name)
    else:
        form = FormClass(instance=obj)
    return render(request, template, {'form': form, 'profile': obj.profile, 'model_name': model_name, 'object': obj})


def _dashboard_delete(request, pk, ModelClass, redirect_name, model_name):
    obj = get_object_or_404(ModelClass, pk=pk, profile__user=request.user)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, f'{model_name} deleted successfully!')
    return redirect(redirect_name)


# ── Skills ──
@login_required(login_url='portfolio:login')
def add_skill(request):
    return _dashboard_add(request, SkillForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Skill')


@login_required(login_url='portfolio:login')
def edit_skill(request, pk):
    return _dashboard_edit(request, pk, Skill, SkillForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Skill')


@login_required(login_url='portfolio:login')
def delete_skill(request, pk):
    return _dashboard_delete(request, pk, Skill, 'portfolio:dashboard', 'Skill')


# ── Experience ──
@login_required(login_url='portfolio:login')
def add_experience(request):
    return _dashboard_add(request, ExperienceForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Experience')


@login_required(login_url='portfolio:login')
def edit_experience(request, pk):
    return _dashboard_edit(request, pk, Experience, ExperienceForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Experience')


@login_required(login_url='portfolio:login')
def delete_experience(request, pk):
    return _dashboard_delete(request, pk, Experience, 'portfolio:dashboard', 'Experience')


# ── Education ──
@login_required(login_url='portfolio:login')
def add_education(request):
    return _dashboard_add(request, EducationForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Education')


@login_required(login_url='portfolio:login')
def edit_education(request, pk):
    return _dashboard_edit(request, pk, Education, EducationForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Education')


@login_required(login_url='portfolio:login')
def delete_education(request, pk):
    return _dashboard_delete(request, pk, Education, 'portfolio:dashboard', 'Education')


# ── Projects ──
@login_required(login_url='portfolio:login')
def add_project(request):
    return _dashboard_add(request, ProjectForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Project')


@login_required(login_url='portfolio:login')
def edit_project(request, pk):
    return _dashboard_edit(request, pk, Project, ProjectForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Project')


@login_required(login_url='portfolio:login')
def delete_project(request, pk):
    return _dashboard_delete(request, pk, Project, 'portfolio:dashboard', 'Project')


# ── Certificates ──
@login_required(login_url='portfolio:login')
def add_certificate(request):
    return _dashboard_add(request, CertificateForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Certificate')


@login_required(login_url='portfolio:login')
def edit_certificate(request, pk):
    return _dashboard_edit(request, pk, Certificate, CertificateForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Certificate')


@login_required(login_url='portfolio:login')
def delete_certificate(request, pk):
    return _dashboard_delete(request, pk, Certificate, 'portfolio:dashboard', 'Certificate')


# ── Social Links ──
@login_required(login_url='portfolio:login')
def add_social(request):
    return _dashboard_add(request, SocialLinkForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Social Link')


@login_required(login_url='portfolio:login')
def edit_social(request, pk):
    return _dashboard_edit(request, pk, SocialLink, SocialLinkForm, 'portfolio/dashboard/form_page.html', 'portfolio:dashboard', 'Social Link')


@login_required(login_url='portfolio:login')
def delete_social(request, pk):
    return _dashboard_delete(request, pk, SocialLink, 'portfolio:dashboard', 'Social Link')


# ── Messages ──
@login_required(login_url='portfolio:login')
def view_messages(request):
    profile = get_object_or_404(Profile, user=request.user)
    msgs = ContactMessage.objects.all().order_by('-created_at')
    return render(request, 'portfolio/dashboard/messages.html', {'messages_list': msgs, 'profile': profile})


@login_required(login_url='portfolio:login')
def message_detail(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    if msg.status == 'new':
        msg.status = 'read'
        msg.save()
    return render(request, 'portfolio/dashboard/message_detail.html', {'msg': msg})


@login_required(login_url='portfolio:login')
def delete_message(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    if request.method == 'POST':
        msg.delete()
        messages.success(request, 'Message deleted.')
    return redirect('portfolio:view_messages')
