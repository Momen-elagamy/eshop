from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class LoyaltyPoints(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    points = models.IntegerField(default=0)
    expiry_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.email} - {self.points} points"

class Reward(models.Model):
    name = models.CharField(max_length=255)
    points_required = models.IntegerField()
    description = models.TextField()

    def __str__(self):
        return self.name
