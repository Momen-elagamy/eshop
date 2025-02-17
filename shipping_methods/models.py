from django.db import models

class ShippingMethod(models.Model):
    name = models.CharField(max_length=255, unique=True)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_time = models.CharField(max_length=255)  # مثال: "3-5 أيام عمل"

    def __str__(self):
        return f"{self.name} - {self.cost}$ ({self.delivery_time})"
