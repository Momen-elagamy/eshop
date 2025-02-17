from rest_framework import generics, permissions
from rest_framework.response import Response
from django.db.models import Count, Avg
from django.contrib.auth import get_user_model
from order.models import Order
from product.models import Product

from .serializers import AnalyticsSerializer

User = get_user_model()

class AnalyticsView(generics.GenericAPIView):
    serializer_class = AnalyticsSerializer
    permission_classes = [permissions.IsAdminUser]  # المشرف فقط يمكنه الوصول

    def get(self, request):
        """إرجاع تحليلات البيانات"""

        # عدد الزوار (عدد المستخدمين)
        visitors = User.objects.count()

        # حساب معدل التحويل (عدد الطلبات ÷ عدد المستخدمين)
        total_orders = Order.objects.count()
        conversion_rate = round((total_orders / visitors) * 100, 2) if visitors else 0

        # متوسط قيمة الطلب
        average_order_value = Order.objects.aggregate(avg_value=Avg('total_price'))['avg_value'] or 0.0

        # أكثر المنتجات مبيعًا
        top_products = (
            Product.objects.annotate(sales=Count('order_items'))
            .order_by('-sales')
            .values('name', 'sales')[:5]
        )
        # نشاط المستخدمين (عدد الطلبات لكل مستخدم)
        user_activity = (
            User.objects.annotate(order_count=Count('order'))
            .order_by('-order_count')
            .values('username', 'order_count')[:5]
        )

        # البيانات النهائية
        data = {
            "visitors": visitors,
            "conversion_rate": conversion_rate,
            "average_order_value": average_order_value,
            "top_products": list(top_products),
            "user_activity": list(user_activity),
        }

        return Response(data)
