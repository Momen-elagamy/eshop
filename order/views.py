from rest_framework import generics, permissions
from .models import Order
from .serializers import OrderSerializer
from notifications.models import Notification

class OrderDetailView(generics.RetrieveAPIView):
    """Fetch order details using order_id (Only Authenticated Users)"""
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]  # Only logged-in users
    lookup_field = 'order_id'  # Use order_id instead of pk

    def get_queryset(self):
        """Ensure users can only access their own orders"""
        return Order.objects.filter(user=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        """إرسال إشعار عند استرجاع تفاصيل الطلب"""
        response = super().retrieve(request, *args, **kwargs)
        order = self.get_object()  # جلب الطلب الحالي
        Notification.objects.create(
            user=order.user,
            message=f"Your order #{order.order_id} has been viewed.",
            type="order"
        )
        return response
