from rest_framework import viewsets, permissions
from .models import ShippingMethod
from .serializers import ShippingMethodSerializer

class ShippingMethodViewSet(viewsets.ModelViewSet):
    queryset = ShippingMethod.objects.all()
    serializer_class = ShippingMethodSerializer
    permission_classes = [permissions.IsAdminUser]  # المسؤول فقط يمكنه إدارة طرق الشحن
