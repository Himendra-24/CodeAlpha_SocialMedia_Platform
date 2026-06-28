from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib import messages
from django.urls import reverse
from .models import Follow
from apps.core.models import Notification

class FollowToggleView(LoginRequiredMixin, View):
    def post(self, request, user_id, *args, **kwargs):
        target_user = get_object_or_404(User, pk=user_id)
        if target_user == request.user:
            messages.error(request, "You cannot follow yourself.")
            return redirect('profiles:profile', username=target_user.username)

        follow_relation = Follow.objects.filter(follower=request.user, following=target_user)
        if follow_relation.exists():
            follow_relation.delete()
            messages.success(request, f"Unfollowed {target_user.username}.")
        else:
            Follow.objects.create(follower=request.user, following=target_user)
            Notification.objects.create(
                recipient=target_user,
                sender=request.user,
                notification_type='follow'
            )
            messages.success(request, f"Now following {target_user.username}.")

        next_url = request.META.get('HTTP_REFERER', reverse('profiles:profile', kwargs={'username': target_user.username}))
        return redirect(next_url)


class FollowersListView(LoginRequiredMixin, ListView):
    model = Follow
    template_name = 'profiles/followers.html'
    context_object_name = 'followers'
    paginate_by = 20

    def get_queryset(self):
        self.profile_user = get_object_or_404(User, username=self.kwargs['username'])
        return Follow.objects.filter(following=self.profile_user).select_related('follower', 'follower__profile')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile_user'] = self.profile_user
        context['following_ids'] = list(self.request.user.following_set.values_list('following_id', flat=True))
        return context


class FollowingListView(LoginRequiredMixin, ListView):
    model = Follow
    template_name = 'profiles/following.html'
    context_object_name = 'following_relations'
    paginate_by = 20

    def get_queryset(self):
        self.profile_user = get_object_or_404(User, username=self.kwargs['username'])
        return Follow.objects.filter(follower=self.profile_user).select_related('following', 'following__profile')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile_user'] = self.profile_user
        context['following_ids'] = list(self.request.user.following_set.values_list('following_id', flat=True))
        return context
