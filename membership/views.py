from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.exceptions import NotFound
from .models import Membership, UserMembership
from .serializers import MembershipSerializer, UserMembershipSerializer

class MembershipListView(generics.ListAPIView):
    queryset = Membership.objects.all()
    serializer_class = MembershipSerializer
    permission_classes = [permissions.AllowAny]

class UserMembershipView(generics.RetrieveAPIView):
    serializer_class = UserMembershipSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        user = self.request.user
        membership = UserMembership.objects.filter(user=user).first()
        if membership:
            return membership
        raise NotFound({"message": "User does not have a membership."})
