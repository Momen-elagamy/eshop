from django.urls import path
from .views import CheckoutView,CheckoutListView

urlpatterns = [
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('checkout/all/', CheckoutListView.as_view(), name='checkout-list'),
]
