from rest_framework import generics
from rest_framework.permissions import IsAdminUser
from .models import SalesReport, UserReport
from .serializers import SalesReportSerializer, UserReportSerializer

class SalesReportView(generics.ListAPIView):
    queryset = SalesReport.objects.all().order_by('-generated_at')[:1]  # آخر تقرير فقط
    serializer_class = SalesReportSerializer
    permission_classes = [IsAdminUser]

class UserReportView(generics.ListAPIView):
    queryset = UserReport.objects.all().order_by('-generated_at')[:1]  # آخر تقرير فقط
    serializer_class = UserReportSerializer
    permission_classes = [IsAdminUser]
