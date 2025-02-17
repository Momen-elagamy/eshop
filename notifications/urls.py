from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NotificationViewSet, NotificationMarkAsReadView

router = DefaultRouter()
router.register(r'notifications', NotificationViewSet, basename='notification')

urlpatterns = [
    path('', include(router.urls)),  # تضمين كل مسارات `ViewSet`
    path('notifications/mark_all_as_read/', NotificationViewSet.as_view({'post': 'mark_all_as_read'}), name='mark-all-as-read'),
    path('<int:pk>/read/', NotificationMarkAsReadView.as_view(), name='notification-mark-read'),
]
