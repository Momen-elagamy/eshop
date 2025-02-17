from rest_framework import generics, permissions,viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Notification
from .serializers import NotificationSerializer



class NotificationViewSet(viewsets.ModelViewSet):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """إرجاع جميع إشعارات المستخدم"""
        return Notification.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        """ضمان تعيين المستخدم عند إنشاء الإشعار"""
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['post'])
    def mark_all_as_read(self, request):
        """وضع جميع الإشعارات كمقروءة"""
        self.get_queryset().update(is_read=True)
        return Response({"message": "All notifications marked as read."})


class NotificationMarkAsReadView(generics.UpdateAPIView):
    """يحدد الإشعار كمقروء"""
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """تأكد من أن المستخدم يمكنه فقط تحديث إشعاراته الخاصة"""
        return Notification.objects.filter(user=self.request.user)
