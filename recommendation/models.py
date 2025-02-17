from django.db import models
from django.contrib.auth import get_user_model
from product.models import Product

User = get_user_model()

class UserActivity(models.Model):
    """ تخزين بيانات التصفح والشراء """
    ACTIVITY_TYPES = [
        ('view', 'Viewed'),  # سجل التصفح
        ('purchase', 'Purchased')  # سجل الشراء
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="activities")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPES)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.activity_type} - {self.product.name}"

class TrendingProduct(models.Model):
    """ تخزين المنتجات الأكثر مبيعًا أو الأعلى تقييمًا """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="trending")
    score = models.FloatField(default=0.0)  # بناءً على عدد المبيعات أو التقييمات

    def __str__(self):
        return f"{self.product.name} - {self.score}"

class UserSimilarity(models.Model):
    """ تخزين مدى تشابه المستخدمين بناءً على نشاطهم """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="similar_users")
    similar_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="similar_to")
    similarity_score = models.FloatField(default=0.0)  # درجة التشابه

    def __str__(self):
        return f"{self.user.username} <-> {self.similar_user.username} ({self.similarity_score})"
