from rest_framework import serializers
from .models import Membership, UserMembership

class MembershipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Membership
        fields = '__all__'

class UserMembershipSerializer(serializers.ModelSerializer):
    membership = MembershipSerializer()

    class Meta:
        model = UserMembership
        fields = ['membership', 'start_date', 'expiry_date', 'is_active']
