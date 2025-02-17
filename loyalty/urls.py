from django.urls import path
from .views import LoyaltyPointsView, RewardListView

urlpatterns = [
    path('points/', LoyaltyPointsView.as_view(), name='loyalty-points'),
    path('rewards/', RewardListView.as_view(), name='reward-list'),
]
