from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import CreateView, UpdateView, DeleteView, DetailView, View
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.urls import reverse_lazy, reverse
from .models import Post, SavedPost
from .forms import PostForm
from apps.comments.models import Comment

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/create.html'
    success_url = reverse_lazy('core:home')

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, "Post shared successfully!")
        return super().form_valid(form)


class PostEditView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/edit.html'

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

    def get_success_url(self):
        messages.success(self.request, "Post updated successfully!")
        return reverse('posts:detail', kwargs={'pk': self.object.pk})


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    success_url = reverse_lazy('core:home')

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

    def post(self, request, *args, **kwargs):
        messages.success(request, "Post deleted successfully.")
        return super().post(request, *args, **kwargs)


class PostDetailView(LoginRequiredMixin, DetailView):
    model = Post
    template_name = 'posts/detail.html'
    context_object_name = 'post'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.object
        context['comments'] = post.comments.filter(parent=None).select_related('user', 'user__profile').prefetch_related('replies', 'replies__user', 'replies__user__profile')
        context['is_liked'] = post.likes.filter(user=self.request.user).exists()
        context['is_saved'] = SavedPost.objects.filter(user=self.request.user, post=post).exists()
        return context


class PostSaveToggleView(LoginRequiredMixin, View):
    def post(self, request, pk, *args, **kwargs):
        post = get_object_or_404(Post, pk=pk)
        saved_post, created = SavedPost.objects.get_or_create(user=request.user, post=post)
        if not created:
            saved_post.delete()
            messages.success(request, "Post removed from bookmarks.")
        else:
            messages.success(request, "Post saved to bookmarks.")
        
        next_url = request.META.get('HTTP_REFERER', reverse('core:home'))
        return redirect(next_url)
