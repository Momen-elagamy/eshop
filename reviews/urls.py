from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ReviewViewSet, ReviewVoteViewSet

router = DefaultRouter()
router.register(r'reviews', ReviewViewSet, basename='review')
router.register(r'review-votes', ReviewVoteViewSet, basename='review-vote')

urlpatterns = [
    path('', include(router.urls)),
]
