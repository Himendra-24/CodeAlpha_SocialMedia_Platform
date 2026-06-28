from django import forms
from .models import Profile

class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['profile_picture', 'cover_image', 'bio', 'location', 'website', 'skills']
        widgets = {
            'bio': forms.Textarea(attrs={
                'class': 'w-full px-md py-sm border border-outline-variant rounded-lg bg-surface-container-lowest focus:ring-2 focus:ring-primary focus:border-primary transition-all outline-none font-body-sm text-body-sm resize-none',
                'placeholder': 'Tell us about your background...',
                'rows': 3
            }),
            'location': forms.TextInput(attrs={
                'class': 'w-full px-md py-sm border border-outline-variant rounded-lg bg-surface-container-lowest focus:ring-2 focus:ring-primary focus:border-primary transition-all outline-none font-body-sm text-body-sm',
                'placeholder': 'San Francisco, CA'
            }),
            'website': forms.URLInput(attrs={
                'class': 'w-full px-md py-sm border border-outline-variant rounded-lg bg-surface-container-lowest focus:ring-2 focus:ring-primary focus:border-primary transition-all outline-none font-body-sm text-body-sm',
                'placeholder': 'https://github.com/yourusername'
            }),
            'skills': forms.TextInput(attrs={
                'class': 'w-full px-md py-sm border border-outline-variant rounded-lg bg-surface-container-lowest focus:ring-2 focus:ring-primary focus:border-primary transition-all outline-none font-body-sm text-body-sm',
                'placeholder': 'Python, Django, React, Kubernetes'
            }),
            'profile_picture': forms.FileInput(attrs={
                'class': 'w-full font-body-sm text-body-sm text-on-surface-variant file:mr-md file:py-xs file:px-md file:rounded-lg file:border-0 file:font-label-md file:bg-primary/10 file:text-primary file:hover:brightness-95 cursor-pointer'
            }),
            'cover_image': forms.FileInput(attrs={
                'class': 'w-full font-body-sm text-body-sm text-on-surface-variant file:mr-md file:py-xs file:px-md file:rounded-lg file:border-0 file:font-label-md file:bg-primary/10 file:text-primary file:hover:brightness-95 cursor-pointer'
            }),
        }
