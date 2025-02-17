from django.db import models

class Analytics(models.Model):
    visitors = models.IntegerField(default=0)
    conversion_rate = models.FloatField(default=0.0)
    average_order_value = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    top_products = models.JSONField(default=list)  # تخزين المنتجات الأكثر مبيعًا في شكل JSON
    user_activity = models.JSONField(default=dict)  # نشاط المستخدمين في شكل JSON
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analytics {self.created_at}"
