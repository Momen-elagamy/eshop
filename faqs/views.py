from rest_framework import generics, permissions
from .models import FAQ
from .serializers import FAQSerializer

class FAQListView(generics.ListAPIView):
    """عرض جميع الأسئلة الشائعة"""
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer

class FAQDetailView(generics.RetrieveAPIView):
    """عرض تفاصيل سؤال معين"""
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer

class FAQCreateView(generics.CreateAPIView):
    """إنشاء سؤال جديد (متاح فقط للإدمن)"""
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer
    permission_classes = [permissions.IsAdminUser]  # السماح فقط للمستخدمين الذين لديهم is_staff=True
