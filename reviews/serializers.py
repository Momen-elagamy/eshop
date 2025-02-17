from rest_framework import serializers
from .models import Review, ReviewVote

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'product', 'user', 'rating', 'comment', 'images', 'created_at']
        read_only_fields = ['user', 'created_at']
    def create(self, validated_data):
        """ تعيين المستخدم تلقائيًا عند إنشاء مراجعة جديدة """
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
class ReviewVoteSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())  # تعيين المستخدم تلقائيًا

    class Meta:
        model = ReviewVote
        fields = ['review', 'user', 'is_helpful']
