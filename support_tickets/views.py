from rest_framework import generics, permissions
from .models import Ticket
from .serializers import TicketSerializer

class TicketListCreateView(generics.ListCreateAPIView):
    serializer_class = TicketSerializer
    permission_classes = [permissions.IsAuthenticated]  # يسمح فقط للمستخدمين المسجلين

    def get_queryset(self):
        """إرجاع التذاكر الخاصة بالمستخدم الحالي"""
        return Ticket.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        """تعيين المستخدم الحالي كصاحب التذكرة"""
        serializer.save(user=self.request.user)


class TicketDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = TicketSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """يسمح للمستخدم فقط بتعديل التذاكر الخاصة به"""
        return Ticket.objects.filter(user=self.request.user)
