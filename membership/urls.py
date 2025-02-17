from django.urls import path
from .views import MembershipListView, UserMembershipView

urlpatterns = [
    path('list/', MembershipListView.as_view(), name='membership-list'),
    path('user/', UserMembershipView.as_view(), name='user-membership'),
]
