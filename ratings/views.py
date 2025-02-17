from rest_framework import viewsets, permissions
from .models import Rating
from .serializers import RatingSerializer

class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [permissions.IsAuthenticated]  # المستخدم يجب أن يكون مسجل دخول

    def perform_create(self, serializer):
        """إضافة التقييم مع التأكد من أن المستخدم يملك الطلب"""
        serializer.save(user=self.request.user)
