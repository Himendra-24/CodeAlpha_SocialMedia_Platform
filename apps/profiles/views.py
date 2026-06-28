from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import DetailView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.models import User
from django.contrib import messages
from django.urls import reverse
from .models import Profile
from .forms import ProfileEditForm
from apps.followers.models import Follow

class ProfileDetailView(LoginRequiredMixin, DetailView):
    model = User
    template_name = 'profiles/profile.html'
    context_object_name = 'profile_user'
    slug_field = 'username'
    slug_url_kwarg = 'username'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile_user = self.get_object()
        
        context['posts'] = profile_user.posts.all().select_related('author', 'author__profile')
        context['followers_count'] = profile_user.followers_set.count()
        context['following_count'] = profile_user.following_set.count()
        context['posts_count'] = profile_user.posts.count()
        
        # Check if the logged-in user follows this user
        if self.request.user != profile_user:
            context['is_following'] = Follow.objects.filter(follower=self.request.user, following=profile_user).exists()
        else:
            context['is_following'] = False
            
        context['liked_post_ids'] = list(self.request.user.likes.values_list('post_id', flat=True))
        context['saved_post_ids'] = list(self.request.user.saved_posts.values_list('post_id', flat=True))
        return context


class ProfileEditView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Profile
    form_class = ProfileEditForm
    template_name = 'profiles/edit_profile.html'

    def test_func(self):
        profile = self.get_object()
        return self.request.user == profile.user

    def get_object(self, queryset=None):
        return get_object_or_404(Profile, user__username=self.kwargs['username'])

    def get_success_url(self):
        messages.success(self.request, "Profile updated successfully!")
        return reverse('profiles:profile', kwargs={'username': self.request.user.username})
