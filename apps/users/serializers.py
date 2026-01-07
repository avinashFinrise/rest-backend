from rest_framework import serializers
from .models import AuthUser, UserRoleMaster


class UserRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserRoleMaster
        fields = ['id', 'role']




class UserSerializer(serializers.ModelSerializer):
    role = UserRoleSerializer(read_only=True)
    role_id = serializers.PrimaryKeyRelatedField(
        queryset=UserRoleMaster.objects.all(),
        source='role',
        write_only=True
    )

    class Meta:
        model = AuthUser
        fields = [
            'id',
            'username',
            'mobile_number',
            'role',
            'role_id',
            'is_active',
            'createddate'
        ]


class UserCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthUser
        fields = ['username', 'mobile_number', 'password', 'role']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = AuthUser(**validated_data)
        user.set_password(password)
        user.save()
        return user


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = AuthUser
        fields = ['username', 'mobile_number', 'password', 'role']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = AuthUser(**validated_data)
        user.set_password(password)   # IMPORTANT
        user.save()
        return user