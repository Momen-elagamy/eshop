from django.db import models

class SalesReport(models.Model):
    total_sales = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    sales_by_payment_method = models.JSONField(default=dict)  # { "visa": 1000, "paypal": 500 }

    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sales Report - {self.generated_at.strftime('%Y-%m-%d')}"

class UserReport(models.Model):
    users_by_login_method = models.JSONField(default=dict)  # { "email": 150, "google": 50 }

    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"User Report - {self.generated_at.strftime('%Y-%m-%d')}"
