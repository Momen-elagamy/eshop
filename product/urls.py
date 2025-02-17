from django.urls import path
from .views import ProductCreateView, ProductSearchView, ProductListView ,ProductDetailsView # Import ProductListView

urlpatterns = [
    path('create/', ProductCreateView.as_view(), name='product-create'),  # Create endpoint
    path('search/', ProductSearchView.as_view(), name='product-search'),  # Search endpoint
    path('api/products/', ProductListView.as_view(), name='api_product_list'),
    path('products/<int:pk>/', ProductDetailsView.as_view(), name='product-detail'),
]
