from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import UserActivity, TrendingProduct, UserSimilarity
from product.models import Product
from product.serializers import ProductSerializer
from django.db.models import Count


class BrowsingHistoryRecommendationView(generics.ListAPIView):
    """ توصيات بناءً على سجل التصفح """
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        viewed_products = UserActivity.objects.filter(user=user, activity_type="view").values_list('product', flat=True)

        if not viewed_products:
            return Product.objects.none()

        recommended_products = Product.objects.filter(
            category__in=Product.objects.filter(id__in=viewed_products).values_list('category', flat=True)).exclude(
            id__in=viewed_products)

        return recommended_products[:10]


class PurchaseRecommendationView(generics.ListAPIView):
    """ توصيات بناءً على عمليات الشراء السابقة """
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        purchased_products = UserActivity.objects.filter(user=user, activity_type="purchase").values_list('product',
                                                                                                          flat=True)

        if not purchased_products:
            return Product.objects.none()

        recommended_products = Product.objects.filter(
            category__in=Product.objects.filter(id__in=purchased_products).values_list('category', flat=True)).exclude(
            id__in=purchased_products)

        return recommended_products[:10]


class TrendingProductsView(generics.ListAPIView):
    """ توصيات بناءً على المنتجات الشائعة """
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return Product.objects.annotate(sales_count=Count('trending')).order_by('-sales_count')[:10]


class CollaborativeFilteringRecommendationView(generics.ListAPIView):
    """ توصيات بناءً على تشابه المستخدمين """
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        similar_users = UserSimilarity.objects.filter(user=user).order_by('-similarity_score').values_list(
            'similar_user', flat=True)

        if not similar_users:
            return Product.objects.none()

        purchased_products = UserActivity.objects.filter(user__in=similar_users, activity_type="purchase").values_list(
            'product', flat=True)
        recommended_products = Product.objects.filter(id__in=purchased_products).exclude(useractivity__user=user,
                                                                                         useractivity__activity_type="purchase")

        return recommended_products[:10]
