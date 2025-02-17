from django.urls import path,include
from .views import UserListView, RegisterView,UserProfileView, OrderHistoryView, WishlistView

urlpatterns = [
    path('users/', UserListView.as_view(), name='user-list'),
    path('register/', RegisterView.as_view(), name='register'),
    path('social/', include('allauth.socialaccount.urls')),
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    path('orders/', OrderHistoryView.as_view(), name='order-history'),
    path('wishlist/', WishlistView.as_view(), name='wishlist'),
]




