from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from apps.posts.models import Post, SavedPost
from apps.comments.models import Comment
from apps.likes.models import Like
from apps.followers.models import Follow
from apps.core.models import Notification

class OrbitWorkflowTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user1 = User.objects.create_user(username='alice', password='password123', email='alice@example.com')
        self.user2 = User.objects.create_user(username='bob', password='password123', email='bob@example.com')

    def test_authentication_workflow(self):
        # Test login
        response = self.client.post(reverse('accounts:login'), {'username': 'alice', 'password': 'password123'})
        self.assertEqual(response.status_code, 302)

    def test_post_creation_and_interaction(self):
        self.client.login(username='alice', password='password123')
        
        # Create Post
        response = self.client.post(reverse('posts:create'), {'content': 'Hello Orbit!'})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Post.objects.count(), 1)
        post = Post.objects.first()
        self.assertEqual(post.content, 'Hello Orbit!')
        self.assertEqual(post.author, self.user1)

        # Bob logs in
        self.client.login(username='bob', password='password123')

        # Toggle Like
        like_response = self.client.post(reverse('likes:toggle_like', kwargs={'post_id': post.id}))
        self.assertEqual(like_response.status_code, 302)
        self.assertEqual(Like.objects.count(), 1)
        self.assertEqual(Notification.objects.filter(recipient=self.user1, notification_type='like').count(), 1)

        # Create Comment
        comment_response = self.client.post(reverse('comments:create_comment', kwargs={'post_id': post.id}), {'content': 'Great post!'})
        self.assertEqual(comment_response.status_code, 302)
        self.assertEqual(Comment.objects.count(), 1)
        self.assertEqual(Notification.objects.filter(recipient=self.user1, notification_type='comment').count(), 1)

        # Save Post
        save_response = self.client.post(reverse('posts:save_toggle', kwargs={'pk': post.id}))
        self.assertEqual(save_response.status_code, 302)
        self.assertEqual(SavedPost.objects.count(), 1)

    def test_follow_workflow(self):
        self.client.login(username='alice', password='password123')
        
        # Follow Bob
        follow_response = self.client.post(reverse('followers:toggle_follow', kwargs={'user_id': self.user2.id}))
        self.assertEqual(follow_response.status_code, 302)
        self.assertEqual(Follow.objects.count(), 1)
        self.assertTrue(Follow.objects.filter(follower=self.user1, following=self.user2).exists())
        self.assertEqual(Notification.objects.filter(recipient=self.user2, notification_type='follow').count(), 1)
