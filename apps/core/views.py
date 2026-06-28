from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, View, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.models import User
from django.db.models import Q, Count
from apps.posts.models import Post, SavedPost
from apps.core.models import Notification
from apps.followers.models import Follow
from apps.likes.models import Like
from apps.comments.models import Comment
from django.contrib import messages

class HomeFeedView(LoginRequiredMixin, ListView):
    model = Post
    template_name = 'core/feed.html'
    context_object_name = 'posts'
    paginate_by = 10

    def get_queryset(self):
        user = self.request.user
        # Get users this user is following
        following_ids = Follow.objects.filter(follower=user).values_list('following_id', flat=True)
        # Filter posts by authors they follow + their own posts
        queryset = Post.objects.filter(Q(author_id__in=following_ids) | Q(author=user)).select_related('author', 'author__profile')
        
        # Fallback to show all posts if feed is empty
        if not queryset.exists():
            queryset = Post.objects.all().select_related('author', 'author__profile')
            
        return queryset.prefetch_related('likes', 'comments')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['liked_post_ids'] = list(user.likes.values_list('post_id', flat=True))
        context['saved_post_ids'] = list(user.saved_posts.values_list('post_id', flat=True))
        return context


class SearchView(LoginRequiredMixin, TemplateView):
    template_name = 'core/search.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get('q', '').strip()
        context['query'] = query
        
        if query:
            context['users'] = User.objects.filter(
                Q(username__icontains=query) |
                Q(first_name__icontains=query) |
                Q(last_name__icontains=query) |
                Q(profile__bio__icontains=query) |
                Q(profile__skills__icontains=query)
            ).distinct().select_related('profile')
            
            context['posts'] = Post.objects.filter(
                Q(content__icontains=query) |
                Q(author__username__icontains=query)
            ).distinct().select_related('author', 'author__profile')
        else:
            context['users'] = []
            context['posts'] = []
            
        context['liked_post_ids'] = list(self.request.user.likes.values_list('post_id', flat=True))
        context['saved_post_ids'] = list(self.request.user.saved_posts.values_list('post_id', flat=True))
        return context


class NotificationsView(LoginRequiredMixin, ListView):
    model = Notification
    template_name = 'core/notifications.html'
    context_object_name = 'notifications'
    paginate_by = 20

    def get_queryset(self):
        return Notification.objects.filter(recipient=self.request.user).select_related('sender', 'sender__profile', 'post')

    def get(self, request, *args, **kwargs):
        response = super().get(request, *args, **kwargs)
        # Mark all unread notifications as read
        Notification.objects.filter(recipient=request.user, is_read=False).update(is_read=True)
        return response


class MarkNotificationReadView(LoginRequiredMixin, View):
    def post(self, request, pk, *args, **kwargs):
        notification = get_object_or_404(Notification, pk=pk, recipient=request.user)
        notification.is_read = True
        notification.save()
        return redirect('core:notifications')


class AdminDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'core/admin_dashboard.html'

    def test_func(self):
        return self.request.user.is_staff

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_users'] = User.objects.count()
        context['total_posts'] = Post.objects.count()
        context['total_likes'] = Like.objects.count()
        context['total_comments'] = Comment.objects.count()
        
        context['latest_users'] = User.objects.order_by('-date_joined')[:5].select_related('profile')
        context['top_posters'] = User.objects.annotate(num_posts=Count('posts')).order_by('-num_posts')[:5]
        
        return context
