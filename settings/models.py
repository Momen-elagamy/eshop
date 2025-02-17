from django.db import models

class SystemSettings(models.Model):
    PAYMENT_METHODS = [
        ('visa', 'Visa'),
        ('mastercard', 'Mastercard'),
        ('paypal', 'PayPal'),
        ('mada', 'Mada'),
        ('cod', 'Cash on Delivery'),
    ]

    LOGIN_METHODS = [
        ('email', 'Email'),
        ('google', 'Google'),
        ('facebook', 'Facebook'),
        ('apple', 'Apple'),
        ('phone', 'Phone'),
    ]

    payment_methods = models.JSONField(default=list)  # قائمة بطرق الدفع المفعلة
    payment_gateway_settings = models.JSONField(default=dict)  # إعدادات بوابة الدفع

    login_methods = models.JSONField(default=list)  # قائمة بطرق تسجيل الدخول المفعلة

    def __str__(self):
        return "System Settings"
