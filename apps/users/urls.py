from django.urls import path
from .views import LoginView, RegisterView, PublicRoleCreateView
from rest_framework_simplejwt.views import TokenRefreshView


urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('token-refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('register/', RegisterView.as_view(), name='register'),
    path('user-role/', PublicRoleCreateView.as_view(), name='user-role'),
]
