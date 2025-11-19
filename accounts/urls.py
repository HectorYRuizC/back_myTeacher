# accounts/urls.py
from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import AuthViewSet, CustomTokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView
from .views import MeView, TutorMeView
from django.urls import path
from .views import MeView, TutorMeView, TutorPublicProfileView



router = DefaultRouter()
router.register(r"auth", AuthViewSet, basename="auth")

urlpatterns = [
    path("token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("me/", MeView.as_view()), 
    path("tutor/me/", TutorMeView.as_view(), name="tutor_me"),
    path("tutors/<int:user_id>/", TutorPublicProfileView.as_view()),
]
urlpatterns += router.urls
