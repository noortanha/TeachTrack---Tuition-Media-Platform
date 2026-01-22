from rest_framework import serializers
from users.models import StudentProfile,TutorProfile,CustomUser
from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer, UserSerializer as BaseUserSerializer


class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
        fields = ['id', 'email', 'first_name', 'last_name', 'address','password', 'phone',  'is_student', 'is_tutor','joined_at']

class UserSerializer(UserCreateSerializer):
    class Meta(BaseUserSerializer.Meta):
        ref_name = 'CustomUser'
        fields = ['id', 'email', 'first_name',
                  'last_name', 'phone','password', 'address','is_student', 'is_tutor','joined_at']


class StudentRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = [
            'email', 'password',
            'first_name', 'last_name',
            'phone', 'address'
        ]

    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name'),
            last_name=validated_data.get('last_name'),
            phone=validated_data.get('phone'),
            address=validated_data.get('address'),
            is_student=True
        )
        return user
    

        
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentProfile
        fields = ['class_level']


class TutorRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = [
            'email', 'password',
            'first_name', 'last_name',
            'phone', 'address'
        ]

    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name'),
            last_name=validated_data.get('last_name'),
            phone=validated_data.get('phone'),
            address=validated_data.get('address'),
            is_tutor=True
        )
        return user




class TutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = TutorProfile
        fields = ['subjects']
