from django.contrib.auth.models import User
from apps.followers.models import Follow
from apps.core.models import Notification

def suggested_users_processor(request):
    if request.user.is_authenticated:
        # Get users that current user is NOT following already, and is not himself/herself
        following_ids = Follow.objects.filter(follower=request.user).values_list('following_id', flat=True)
        suggested = User.objects.exclude(id__in=list(following_ids) + [request.user.id])[:5]
        
        # Unread notifications count
        unread_count = Notification.objects.filter(recipient=request.user, is_read=False).count()
        
        return {
            'suggested_users': suggested,
            'unread_notifications_count': unread_count
        }
    return {}
