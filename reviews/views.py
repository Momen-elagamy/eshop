from rest_framework import viewsets, permissions
from rest_framework.response import Response
from .models import Review, ReviewVote
from .serializers import ReviewSerializer, ReviewVoteSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        """إرجاع جميع المراجعات لمنتج معين"""
        product_id = self.request.query_params.get('product_id')
        if product_id:
            return Review.objects.filter(product_id=product_id)
        return Review.objects.all()

    def perform_create(self, serializer):
        """ربط المراجعة بالمستخدم الحالي"""
        serializer.save(user=self.request.user)

class ReviewVoteViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewVoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """إرجاع جميع التقييمات التي قام بها المستخدم"""
        return ReviewVote.objects.filter(user=self.request.user)


    def perform_create(self, serializer):
        """تعيين المستخدم عند التصويت على مراجعة"""
        serializer.save(user=self.request.user)