from rest_framework import serializers
from .models import Ticket

class TicketSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)  # لعرض اسم المستخدم بدلاً من ID

    class Meta:
        model = Ticket
        fields = ['id', 'user', 'subject', 'message', 'status', 'created_at']
