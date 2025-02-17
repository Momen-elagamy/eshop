from rest_framework import generics
from rest_framework.permissions import IsAdminUser
from .models import SystemSettings
from .serializers import SystemSettingsSerializer

class SystemSettingsView(generics.RetrieveUpdateAPIView):
    queryset = SystemSettings.objects.all()
    serializer_class = SystemSettingsSerializer
    permission_classes = [IsAdminUser]

    def get_object(self):
        return SystemSettings.objects.first()