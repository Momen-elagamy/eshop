from rest_framework import serializers
from .models import ReturnRequest

class ReturnRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReturnRequest
        fields = ['id', 'order', 'user', 'reason', 'status', 'created_at']
        read_only_fields = ['user', 'status', 'created_at']

    def create(self, validated_data):
        """تعيين المستخدم تلقائيًا عند إنشاء طلب إرجاع"""
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
