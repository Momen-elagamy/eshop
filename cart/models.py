from django.db import models
from django.contrib.auth.models import User
from product.models import Product
from decimal import Decimal
class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def subtotal(self):
        return sum(item.total_price() for item in self.cart_items.all())

    def total(self):
        return self.subtotal() + self.tax() + self.shipping_fee()

    def tax(self):
        return self.subtotal() * Decimal('0.1')  # ✅ Use Decimal instead of float

    def shipping_fee(self):
        return 10 if self.subtotal() > 0 else 0  # Flat rate shipping fee

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name="cart_items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total_price(self):
        return (self.product.price * self.quantity)