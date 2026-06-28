from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from apps.posts.models import Post
from apps.core.models import Notification
from .models import Comment

class CommentCreateView(LoginRequiredMixin, View):
    def post(self, request, post_id, *args, **kwargs):
        post = get_object_or_404(Post, pk=post_id)
        content = request.POST.get('content', '').strip()
        parent_id = request.POST.get('parent_id')
        
        if content:
            parent_comment = None
            if parent_id:
                parent_comment = get_object_or_404(Comment, pk=parent_id)
            
            comment = Comment.objects.create(
                post=post,
                user=request.user,
                content=content,
                parent=parent_comment
            )
            
            # Dispatch notifications
            if parent_comment:
                if parent_comment.user != request.user:
                    Notification.objects.create(
                        recipient=parent_comment.user,
                        sender=request.user,
                        notification_type='reply',
                        post=post
                    )
            else:
                if post.author != request.user:
                    Notification.objects.create(
                        recipient=post.author,
                        sender=request.user,
                        notification_type='comment',
                        post=post
                    )
            
            messages.success(request, "Comment added successfully!")
        else:
            messages.error(request, "Comment content cannot be empty.")
            
        return redirect('posts:detail', pk=post.id)
