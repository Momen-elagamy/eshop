from django.urls import path
from .views import ProductListView, OrderListView, UserListView

urlpatterns = [
    path('products/', ProductListView.as_view(), name='dashboard-products'),
    path('orders/', OrderListView.as_view(), name='dashboard-orders'),
    path('users/', UserListView.as_view(), name='dashboard-users'),
]
