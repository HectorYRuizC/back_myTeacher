# accounts/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import User
from .serializers import UserSerializer, RegisterSerializer, LoginSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .serializers import UserSerializer, TutorProfileSerializer
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView
from .models import TutorProfile
from .serializers import PublicTutorSerializer



from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["role"] = user.role
        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        # adjuntar info del usuario
        data["user"] = UserSerializer(self.user).data
        return data

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class AuthViewSet(viewsets.GenericViewSet):
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer

    @action(detail=False, methods=["post"], permission_classes=[AllowAny])
    def register(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({"message":"Usuario creado", "user": UserSerializer(user).data}, status=status.HTTP_201_CREATED)

    # login se maneja con simplejwt endpoint (CustomTokenObtainPairView) en urls

class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)

    def patch(self, request):
        user = request.user
        data = request.data

        if "full_name" in data:
            user.full_name = data["full_name"]

        if "phone" in data:
            user.phone = data["phone"]

        user.save()
        return Response(UserSerializer(user).data)
    
    
    
class TutorMeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if not hasattr(request.user, "tutor_profile"):
            return Response({"detail": "Este usuario no es tutor"}, status=400)

        return Response(TutorProfileSerializer(request.user.tutor_profile).data)

    def patch(self, request):
        if not hasattr(request.user, "tutor_profile"):
            return Response({"detail": "Este usuario no es tutor"}, status=400)

        tutor = request.user.tutor_profile
        data = request.data

        # solo permitir editar estos campos
        allowed = ["bio", "address", "lat", "lng"]

        for field in allowed:
            if field in data:
                setattr(tutor, field, data[field])

        tutor.save()

        return Response(TutorProfileSerializer(tutor).data)


class TutorPublicProfileView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, user_id):
        try:
            user = User.objects.get(id=user_id, role="tutor")
        except User.DoesNotExist:
            return Response({"detail": "Tutor no encontrado"}, status=404)

        if not hasattr(user, "tutor_profile"):
            return Response({"detail": "Este tutor no tiene perfil de tutor"}, status=404)

        return Response(PublicTutorSerializer(user).data)



