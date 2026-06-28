from django.urls import path
from .views import ProfileDetailView, ProfileEditView

app_name = 'profiles'

urlpatterns = [
    path('<str:username>/', ProfileDetailView.as_view(), name='profile'),
    path('<str:username>/edit/', ProfileEditView.as_view(), name='edit'),
]
