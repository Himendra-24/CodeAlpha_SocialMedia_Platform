from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse
from apps.posts.models import Post
from apps.core.models import Notification
from .models import Like

class LikeToggleView(LoginRequiredMixin, View):
    def post(self, request, post_id, *args, **kwargs):
        post = get_object_or_404(Post, pk=post_id)
        like_relation = Like.objects.filter(post=post, user=request.user)
        
        if like_relation.exists():
            like_relation.delete()
            messages.success(request, "Unliked post.")
        else:
            Like.objects.create(post=post, user=request.user)
            if post.author != request.user:
                Notification.objects.create(
                    recipient=post.author,
                    sender=request.user,
                    notification_type='like',
                    post=post
                )
            messages.success(request, "Liked post.")

        next_url = request.META.get('HTTP_REFERER', reverse('core:home'))
        return redirect(next_url)
