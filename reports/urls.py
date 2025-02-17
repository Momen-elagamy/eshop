from django.urls import path
from .views import SalesReportView, UserReportView

urlpatterns = [
    path('sales/', SalesReportView.as_view(), name='sales-report'),
    path('users/', UserReportView.as_view(), name='user-report'),
]
