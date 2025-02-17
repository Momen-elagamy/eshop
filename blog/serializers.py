from rest_framework import serializers
from .models import BlogPost, Comment


class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = ['id', 'title', 'content', 'author', 'published_at', 'tags']
        extra_kwargs = {'author': {'required': False}}  # اجعل الحقل غير مطلوب

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user  # تعيين المستخدم الحالي كمؤلف
        return super().create(validated_data)


class CommentSerializer(serializers.ModelSerializer):
    user_name = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Comment
        fields = ["id", "post", "user", "user_name", "content", "created_at"]
