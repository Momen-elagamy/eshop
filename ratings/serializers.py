from rest_framework import serializers
from .models import Rating

class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = ['id', 'order', 'user', 'delivery_rating', 'product_rating', 'comments', 'created_at']
        read_only_fields = ['user', 'created_at']  # المستخدم يتم تعيينه تلقائيًا من الطلب

    def create(self, validated_data):
        """تعيين المستخدم تلقائيًا عند إنشاء التقييم"""
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
