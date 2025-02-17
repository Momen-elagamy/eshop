from rest_framework import serializers
from .models import Product, Tag

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['name']

class ProductSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)  # Serialize tags as a list of tag names
    price_in_currency = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'price', 'price_in_currency', 'image', 'rating',
            'stock', 'category', 'tags', 'is_featured', 'brand', 'color', 'size'
        ]

    def get_price_in_currency(self, obj):
        """ إرجاع السعر المحوّل بناءً على العملة المختارة من الجلسة. """
        request = self.context.get('request')
        return obj.get_price_in_currency(request)
