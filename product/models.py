from django.db import models
from category.models import Category
from currencies.models import Currency  # استيراد العملة فقط مرة واحدة

class Tag(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    stock = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag, blank=True)
    is_featured = models.BooleanField(default=False)
    brand = models.CharField(max_length=100, blank=True, null=True)
    color = models.CharField(max_length=50, blank=True, null=True)
    size = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.name

    def get_price_in_currency(self, request):
        """ إرجاع السعر المحوّل بناءً على العملة المختارة من الجلسة. """
        currency_code = request.session.get('currency', 'USD')  # العملة الافتراضية
        try:
            currency = Currency.objects.get(code=currency_code)
            return round(self.price * currency.exchange_rate, 2)
        except Currency.DoesNotExist:
            return self.price
