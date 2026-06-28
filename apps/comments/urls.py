from django.urls import path
from .views import CommentCreateView

app_name = 'comments'

urlpatterns = [
    path('create/<int:post_id>/', CommentCreateView.as_view(), name='create_comment'),
]
