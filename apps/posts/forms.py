from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'w-full px-md py-sm border border-outline-variant rounded-lg bg-surface-container-lowest focus:ring-2 focus:ring-primary focus:border-primary transition-all outline-none font-body-sm text-body-sm resize-none',
                'placeholder': 'Share your technical insights...',
                'rows': 4
            }),
            'image': forms.FileInput(attrs={
                'class': 'w-full font-body-sm text-body-sm text-on-surface-variant file:mr-md file:py-xs file:px-md file:rounded-lg file:border-0 file:font-label-md file:bg-primary/10 file:text-primary file:hover:brightness-95 cursor-pointer'
            }),
        }
