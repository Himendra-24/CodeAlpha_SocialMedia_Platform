from django.urls import path
from .views import FollowToggleView, FollowersListView, FollowingListView

app_name = 'followers'

urlpatterns = [
    path('toggle/<int:user_id>/', FollowToggleView.as_view(), name='toggle_follow'),
    path('<str:username>/followers/', FollowersListView.as_view(), name='followers_list'),
    path('<str:username>/following/', FollowingListView.as_view(), name='following_list'),
]
