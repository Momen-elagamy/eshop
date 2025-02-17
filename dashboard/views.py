from rest_framework.permissions import IsAdminUser
from rest_framework.generics import ListAPIView
from product.models import Product
from order.models import Order
from django.contrib.auth import get_user_model
from .serializers import ProductSerializer, OrderSerializer, UserSerializer

User = get_user_model()

class ProductListView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminUser]

class OrderListView(ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAdminUser]

class UserListView(ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]
