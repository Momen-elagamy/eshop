from django.urls import path
from .views import switch_currency

urlpatterns = [
    path('switch-currency/<str:code>/', switch_currency, name='switch_currency'),
]
