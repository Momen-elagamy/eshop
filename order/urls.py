from django.urls import path
from .views import OrderDetailView

urlpatterns = [
    path('order/<str:order_id>/', OrderDetailView.as_view(), name='order-detail'),  # Get order details
]
