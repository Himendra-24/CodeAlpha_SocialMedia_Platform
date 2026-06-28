from django.urls import path
from .views import PostCreateView, PostEditView, PostDeleteView, PostDetailView, PostSaveToggleView

app_name = 'posts'

urlpatterns = [
    path('create/', PostCreateView.as_view(), name='create'),
    path('<int:pk>/', PostDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', PostEditView.as_view(), name='edit'),
    path('<int:pk>/delete/', PostDeleteView.as_view(), name='delete'),
    path('<int:pk>/save/', PostSaveToggleView.as_view(), name='save_toggle'),
]
