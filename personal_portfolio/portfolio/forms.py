from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import (
    Profile, Skill, Experience, Education,
    Project, Certificate, ContactMessage, SocialLink
)


# ──────────────────────────────────────────────
#  Authentication Forms
# ──────────────────────────────────────────────
class RegistrationForm(UserCreationForm):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Choose a username',
            'autocomplete': 'username',
        }),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'you@example.com',
            'autocomplete': 'email',
        }),
    )
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Create a strong password',
            'autocomplete': 'new-password',
        }),
    )
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Confirm your password',
            'autocomplete': 'new-password',
        }),
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Username or Email',
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Username or email',
            'autocomplete': 'username',
        }),
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Password',
            'autocomplete': 'current-password',
        }),
    )


# ──────────────────────────────────────────────
#  Contact Form
# ──────────────────────────────────────────────
class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your full name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'you@example.com',
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Subject of your message',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-input form-textarea',
                'placeholder': 'Write your message here...',
                'rows': 5,
            }),
        }


# ──────────────────────────────────────────────
#  Dashboard / Admin Forms
# ──────────────────────────────────────────────
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'full_name', 'professional_title', 'hero_titles', 'bio', 'profile_image',
            'phone', 'email', 'location', 'website',
            'github', 'linkedin', 'twitter', 'resume_file',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'John Doe'}),
            'professional_title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Full-Stack Developer'}),
            'hero_titles': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'UI/UX Designer, Problem Solver, Creative Thinker'
            }),
            'bio': forms.Textarea(attrs={'class': 'form-input form-textarea', 'rows': 4, 'placeholder': 'Tell visitors about yourself...'}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+1 (555) 123-4567'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'contact@example.com'}),
            'location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'City, Country'}),
            'website': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'https://yourwebsite.com'}),
            'github': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'https://github.com/username'}),
            'linkedin': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'https://linkedin.com/in/username'}),
            'twitter': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'https://twitter.com/username'}),
        }


class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'level', 'category', 'proficiency', 'icon_class', 'order']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Python'}),
            'level': forms.Select(attrs={'class': 'form-input'}),
            'category': forms.Select(attrs={'class': 'form-input'}),
            'proficiency': forms.NumberInput(attrs={'class': 'form-input', 'min': 0, 'max': 100}),
            'icon_class': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. fab fa-python'}),
            'order': forms.NumberInput(attrs={'class': 'form-input', 'min': 0}),
        }


class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = [
            'job_title', 'company', 'company_logo', 'location',
            'start_date', 'end_date', 'is_current', 'description', 'technologies', 'order',
        ]
        widgets = {
            'job_title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Senior Developer'}),
            'company': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Google'}),
            'location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. San Francisco, CA'}),
            'start_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'is_current': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'description': forms.Textarea(attrs={'class': 'form-input form-textarea', 'rows': 4}),
            'technologies': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Python, Django, PostgreSQL'}),
            'order': forms.NumberInput(attrs={'class': 'form-input', 'min': 0}),
        }


class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = [
            'degree', 'field_of_study', 'institution', 'institution_logo',
            'location', 'start_date', 'end_date', 'is_current', 'gpa', 'description', 'order',
        ]
        widgets = {
            'degree': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Bachelor of Science'}),
            'field_of_study': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Computer Science'}),
            'institution': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. MIT'}),
            'location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Cambridge, MA'}),
            'start_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'is_current': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'gpa': forms.NumberInput(attrs={'class': 'form-input', 'step': 0.01}),
            'description': forms.Textarea(attrs={'class': 'form-input form-textarea', 'rows': 3}),
            'order': forms.NumberInput(attrs={'class': 'form-input', 'min': 0}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            'title', 'description', 'short_description', 'thumbnail',
            'project_url', 'github_url', 'technologies', 'status',
            'is_featured', 'start_date', 'end_date', 'order',
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Project Title'}),
            'description': forms.Textarea(attrs={'class': 'form-input form-textarea', 'rows': 4}),
            'short_description': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Brief one-liner'}),
            'project_url': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'https://your-project.com'}),
            'github_url': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'https://github.com/repo'}),
            'technologies': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'React, Node.js, MongoDB'}),
            'status': forms.Select(attrs={'class': 'form-input'}),
            'is_featured': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'start_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'order': forms.NumberInput(attrs={'class': 'form-input', 'min': 0}),
        }


class CertificateForm(forms.ModelForm):
    class Meta:
        model = Certificate
        fields = [
            'title', 'issuing_organization', 'issue_date',
            'expiry_date', 'credential_id', 'credential_url',
            'certificate_image', 'order',
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Certificate Title'}),
            'issuing_organization': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Coursera'}),
            'issue_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'expiry_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'credential_id': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Credential ID'}),
            'credential_url': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'https://verify.cert.com/...'}),
            'order': forms.NumberInput(attrs={'class': 'form-input', 'min': 0}),
        }


class SocialLinkForm(forms.ModelForm):
    class Meta:
        model = SocialLink
        fields = ['platform', 'url', 'icon_class', 'order']
        widgets = {
            'platform': forms.Select(attrs={'class': 'form-input'}),
            'url': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'https://...'}),
            'icon_class': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'fab fa-github'}),
            'order': forms.NumberInput(attrs={'class': 'form-input', 'min': 0}),
        }
