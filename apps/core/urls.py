from django.urls import path
from .views import HomeFeedView, SearchView, NotificationsView, MarkNotificationReadView, AdminDashboardView

app_name = 'core'

urlpatterns = [
    path('', HomeFeedView.as_view(), name='home'),
    path('search/', SearchView.as_view(), name='search'),
    path('notifications/', NotificationsView.as_view(), name='notifications'),
    path('notifications/read/<int:pk>/', MarkNotificationReadView.as_view(), name='mark_read'),
    path('admin-dashboard/', AdminDashboardView.as_view(), name='admin_dashboard'),
]
