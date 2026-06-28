from django.urls import path
from .views import LikeToggleView

app_name = 'likes'

urlpatterns = [
    path('toggle/<int:post_id>/', LikeToggleView.as_view(), name='toggle_like'),
]
