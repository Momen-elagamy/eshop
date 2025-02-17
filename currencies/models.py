from django.db import models

class Currency(models.Model):
    currency_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    code = models.CharField(max_length=3, unique=True)  # مثل USD, SAR
    exchange_rate = models.DecimalField(max_digits=10, decimal_places=4, default=1.0000)  # نسبة التحويل إلى العملة الافتراضية

    def __str__(self):
        return f"{self.name} ({self.code})"
