from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework import status
from .models import Checkout
from .serializers import CheckoutSerializer

class CheckoutView(generics.CreateAPIView):
    queryset = Checkout.objects.all()
    serializer_class = CheckoutSerializer
    permission_classes = [permissions.IsAuthenticated]  # Only logged-in users can checkout

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CheckoutListView(generics.ListAPIView):

    queryset = Checkout.objects.all()
    serializer_class = CheckoutSerializer
    permission_classes = [permissions.IsAuthenticated]