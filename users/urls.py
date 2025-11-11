from django.urls import path
from .views import LoginView, AdminOnlyView, UserOnlyView

urlpatterns = [
    path('login/', LoginView.as_view(), name="login"),
    path('user-endpoint/', UserOnlyView.as_view(), name="user-endpoint"),
    path('admin-endpoint/', AdminOnlyView.as_view(), name="admin-endpoint"),
]
