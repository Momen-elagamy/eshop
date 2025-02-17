from rest_framework import serializers
from .models import Recommendation
from product.serializers import ProductSerializer

class RecommendationSerializer(serializers.ModelSerializer):
    recommended_products = ProductSerializer(many=True)
    class Meta:
        model = Recommendation
        fields = ['user', 'recommended_products', 'based_on', 'created_at']
