from rest_framework import generics, permissions
from .models import LoyaltyPoints, Reward
from .serializers import LoyaltyPointsSerializer, RewardSerializer
from django.utils.timezone import now
from datetime import timedelta

class LoyaltyPointsView(generics.RetrieveAPIView):
    serializer_class = LoyaltyPointsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        user = self.request.user
        loyalty_points, created = LoyaltyPoints.objects.get_or_create(
            user=user,
            defaults={"points": 0, "expiry_date": now().date() + timedelta(days=365)}
        )
        return loyalty_points
class RewardListView(generics.ListAPIView):
    queryset = Reward.objects.all()
    serializer_class = RewardSerializer
