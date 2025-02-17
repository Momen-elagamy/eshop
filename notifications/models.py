from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

class Notification(models.Model):
    """ نموذج تخزين الإشعارات """
    NOTIFICATION_TYPES = [
        ('order', 'New Order'),
        ('delivery', 'Delivery Update'),
        ('offer', 'Special Offer'),
        ('system', 'System Notification'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    message = models.TextField()
    type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.type} - {'Read' if self.is_read else 'Unread'}"
