# accounts/serializers.py
from rest_framework import serializers
from .models import User, TutorProfile, StudentProfile
from django.contrib.auth import authenticate

class TutorProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = TutorProfile
        exclude = ("id",)

class UserSerializer(serializers.ModelSerializer):
    tutor_profile = TutorProfileSerializer(read_only=True)
    class Meta:
        model = User
        fields = ("id", "email", "full_name", "phone", "role", "created_at", "tutor_profile")

class RegisterSerializer(serializers.Serializer):
    role = serializers.ChoiceField(choices=("student","tutor"))
    full_name = serializers.CharField()
    email = serializers.EmailField()
    phone = serializers.CharField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True)

    # campos para tutor
    specialty = serializers.CharField(required=False, allow_blank=True)
    experience = serializers.CharField(required=False, allow_blank=True)
    education_level = serializers.CharField(required=False, allow_blank=True)
    subjects = serializers.CharField(required=False, allow_blank=True)
    bio = serializers.CharField(required=False, allow_blank=True)
    modality = serializers.CharField(required=False, allow_blank=True)
    hourly_rate = serializers.IntegerField(required=False)

    def validate(self, data):
        if User.objects.filter(email=data["email"]).exists():
            raise serializers.ValidationError("Correo ya registrado")
        if data["role"] == "tutor":
            required = ["specialty","experience","education_level","subjects","bio","modality","hourly_rate"]
            for r in required:
                if not data.get(r):
                    raise serializers.ValidationError({r: "Este campo es obligatorio para tutores"})
        return data

    def create(self, validated_data):
        role = validated_data.pop("role")
        password = validated_data.pop("password")
        user = User.objects.create(
            role=role,
            email=validated_data.pop("email"),
            full_name=validated_data.pop("full_name"),
            phone=validated_data.get("phone","")
        )
        user.set_password(password)
        user.save()

        if role == "tutor":
            TutorProfile.objects.create(
                user=user,
                specialty=validated_data.pop("specialty"),
                experience=validated_data.pop("experience"),
                education_level=validated_data.pop("education_level"),
                subjects=validated_data.pop("subjects"),
                bio=validated_data.pop("bio"),
                modality=validated_data.pop("modality"),
                hourly_rate=validated_data.pop("hourly_rate")
            )
        else:
            StudentProfile.objects.create(user=user)

        return user

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(username=data["email"], password=data["password"])
        if not user:
            raise serializers.ValidationError("Credenciales inválidas")
        if not user.is_active:
            raise serializers.ValidationError("Usuario inactivo")
        return user

class PublicTutorSerializer(serializers.ModelSerializer):
    tutor_profile = TutorProfileSerializer()

    class Meta:
        model = User
        fields = ("id", "email", "full_name", "phone", "role", "tutor_profile")
