from django.urls import path
from .views import CartDetailView, AddToCartView, UpdateCartItemView, RemoveFromCartView

urlpatterns = [
    path('cart/', CartDetailView.as_view(), name="cart-detail"),
    path('cart/add/', AddToCartView.as_view(), name="add-to-cart"),
    path('cart/update/<int:pk>/', UpdateCartItemView.as_view(), name="update-cart-item"),
    path('cart/remove/<int:pk>/', RemoveFromCartView.as_view(), name="remove-cart-item"),
]
