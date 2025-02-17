from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Ad
from .serializers import AdSerializer

class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.all()
    serializer_class = AdSerializer

    @action(detail=True, methods=['post'])
    def click(self, request, pk=None):
        """زيادة عدد النقرات عند الضغط على الإعلان"""
        ad = self.get_object()
        ad.clicks += 1
        ad.save()
        return Response({'message': 'Ad clicked!', 'clicks': ad.clicks})
