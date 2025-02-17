from rest_framework import serializers
from .models import Order
from shipping_methods.serializers import ShippingMethodSerializer
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    """Serializer لعرض معلومات المستخدم في الطلب"""

    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class OrderSerializer(serializers.ModelSerializer):
    """Serializer يعرض تفاصيل الطلب بالكامل"""
    shipping_method = ShippingMethodSerializer(read_only=True)  # نعرض تفاصيل الشحن
    user = UserSerializer(read_only=True)  # نعرض بيانات المستخدم

    class Meta:
        model = Order
        fields = ['id', 'order_id', 'user', 'shipping_method', 'status', 'total_price', 'shipping_fee', 'tax', 'date']
