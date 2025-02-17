from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal


class Checkout(models.Model):
    PAYMENT_METHODS = [
        ('visa', 'Visa'),
        ('mastercard', 'Mastercard'),
        ('paypal', 'PayPal'),
        ('mada', 'Mada'),
        ('cod', 'Cash on Delivery'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # Shipping Information
    name = models.CharField(max_length=255)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100)

    # Payment Information
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    card_number = models.CharField(max_length=16, blank=True, null=True)
    expiry_date = models.CharField(max_length=7, blank=True, null=True)
    cvv = models.CharField(max_length=4, blank=True, null=True)
    paypal_email = models.EmailField(blank=True, null=True)

    # Order Summary
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order by {self.user.username} - {self.total_price}"
