from django.urls import path
from .views import FAQListView, FAQDetailView, FAQCreateView

urlpatterns = [
    path('', FAQListView.as_view(), name='faq-list'),
    path('<int:pk>/', FAQDetailView.as_view(), name='faq-detail'),
    path('create/', FAQCreateView.as_view(), name='faq-create'),  # إضافة الأسئلة متاح فقط للإدمن
]
