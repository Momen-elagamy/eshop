from django.urls import path
from .views import (
    BrowsingHistoryRecommendationView,
    PurchaseRecommendationView,
    TrendingProductsView,
    CollaborativeFilteringRecommendationView
)

urlpatterns = [
    path('browsing/', BrowsingHistoryRecommendationView.as_view(), name="browsing-recommendations"),
    path('purchases/', PurchaseRecommendationView.as_view(), name="purchase-recommendations"),
    path('trending/', TrendingProductsView.as_view(), name="trending-recommendations"),
    path('collaborative/', CollaborativeFilteringRecommendationView.as_view(), name="collaborative-recommendations"),
]
