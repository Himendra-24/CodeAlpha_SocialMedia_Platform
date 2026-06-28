from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(max_length=500, blank=True)
    profile_picture = models.ImageField(upload_to='avatars/', default='avatars/default.png', blank=True)
    cover_image = models.ImageField(upload_to='covers/', default='covers/default.png', blank=True)
    location = models.CharField(max_length=100, blank=True)
    website = models.URLField(blank=True)
    skills = models.CharField(max_length=255, blank=True, help_text="Comma-separated skills/interests")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s profile"

    @property
    def get_skills_list(self):
        if self.skills:
            return [s.strip() for s in self.skills.split(',') if s.strip()]
        return []
