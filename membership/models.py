from django.db import models
from django.conf import settings
from django.utils.timezone import now
from datetime import timedelta


class Membership(models.Model):
    DURATION_CHOICES = [
        ('monthly', 'Monthly'),
        ('yearly', 'Yearly'),
    ]

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=10, choices=DURATION_CHOICES)
    benefits = models.TextField()

    def __str__(self):
        return self.name


class UserMembership(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    membership = models.ForeignKey(Membership, on_delete=models.SET_NULL, null=True, blank=True)
    start_date = models.DateTimeField(auto_now_add=True)
    expiry_date = models.DateTimeField()

    def save(self, *args, **kwargs):
        if not self.expiry_date:
            self.expiry_date = now() + timedelta(days=30 if self.membership.duration == 'monthly' else 365)
        super().save(*args, **kwargs)

    def is_active(self):
        return self.expiry_date > now()

    def __str__(self):
        return f"{self.user.email} - {self.membership.name if self.membership else 'No Membership'}"
