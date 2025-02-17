from rest_framework import viewsets, permissions
from .models import ReturnRequest
from .serializers import ReturnRequestSerializer

class ReturnRequestViewSet(viewsets.ModelViewSet):
    queryset = ReturnRequest.objects.all()
    serializer_class = ReturnRequestSerializer

    def get_permissions(self):
        """تحديد الصلاحيات بناءً على نوع الطلب"""
        if self.action in ['create', 'list', 'retrieve']:
            return [permissions.IsAuthenticated()]  # المستخدم يمكنه إضافة وعرض طلباته
        return [permissions.IsAdminUser()]  # المسؤول فقط يمكنه الموافقة أو الرفض

    def perform_create(self, serializer):
        """إنشاء طلب الإرجاع وربط المستخدم به"""
        serializer.save(user=self.request.user)
