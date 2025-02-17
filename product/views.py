# views.py
from rest_framework import generics, permissions, filters,status
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product
from .serializers import ProductSerializer
import django_filters
from rest_framework.response import Response

# Custom FilterSet for Product model
class ProductFilter(django_filters.FilterSet):
    price_range = django_filters.RangeFilter(field_name="price")  # Filter by price range
    rating = django_filters.NumberFilter(field_name="rating", lookup_expr='gte')  # Filter by minimum rating
    name = django_filters.CharFilter(field_name="name", lookup_expr='icontains')  # Filter by name (case-insensitive)

    class Meta:
        model = Product
        fields = ['price_range', 'rating', 'name']  # Fields available for filtering

# View for admin users to add products
class ProductCreateView(generics.CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAdminUser]  # Restrict to admin users

# View for all users to search and filter products
class ProductSearchView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # Enable both DjangoFilterBackend and SearchFilter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]

    # Specify the filterset class for DjangoFilterBackend
    filterset_class = ProductFilter

    # Specify the fields to search across
    search_fields = [
        'name',             # CharField for product name
        'tags__name',       # Related field through ManyToMany for tag name
        'category__name'    # Related field through ForeignKey for category name
    ]

# View for listing all products (with filter and search)
class ProductListView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # Enable both DjangoFilterBackend and SearchFilter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]

    # Specify the filterset class for DjangoFilterBackend
    filterset_class = ProductFilter

    # Specify the fields to search across
    search_fields = [
        'name',             # CharField for product name
        'tags__name',       # Related field through ManyToMany for tag name
        'category__name'    # Related field through ForeignKey for category name
    ]
class ProductDetailsView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    def get(self, request, *args, **kwargs):
        try:
            product = self.get_object()
            serializer = self.get_serializer(product)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )