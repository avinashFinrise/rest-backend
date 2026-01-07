from django.contrib.auth import authenticate
from rest_framework import status, viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from .models import AuthUser, UserRoleMaster
from .serializers import (
    UserSerializer,
    UserCreateSerializer,
    UserRoleSerializer,
    RegisterSerializer
)
from .permissions import IsAdmin

class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response(
                {'detail': 'Username and password are required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = authenticate(username=username, password=password)

        if not user:
            return Response(
                {'detail': 'Invalid credentials'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken.for_user(user)

        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': {
                'id': user.id,
                'username': user.username,
                'mobile_number': user.mobile_number,
                'role': user.role.role if user.role else None
            }
        }, status=status.HTTP_200_OK)

class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            return Response(
                {
                    'id': user.id,
                    'username': user.username,
                    'mobile_number': user.mobile_number,
                    'role': user.role.role if user.role else None,
                    'message': 'User registered successfully'
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PublicRoleCreateView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = UserRoleSerializer(data=request.data)

        if serializer.is_valid():
            role = serializer.save()
            return Response(
                {
                    'id': role.id,
                    'role': role.role,
                    'message': 'Role created successfully'
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
