from django.db import models
from django.contrib.auth import get_user_model
from order.models import Order

User = get_user_model()

class Rating(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="rating")  # كل طلب يمكن تقييمه مرة واحدة
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="ratings")  # المستخدم الذي قام بالتقييم
    delivery_rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])  # تقييم التوصيل (1-5 نجوم)
    product_rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])  # تقييم المنتج (1-5 نجوم)
    comments = models.TextField(blank=True, null=True)  # تعليقات اختيارية
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.order.id} - {self.user.username} (Delivery: {self.delivery_rating}, Product: {self.product_rating})"
