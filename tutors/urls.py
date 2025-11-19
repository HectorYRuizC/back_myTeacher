from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TutorListViewSet, TutorAdminViewSet, AvailabilityViewSet

router = DefaultRouter()

# Public tutor list
router.register("list", TutorListViewSet, basename="tutor-list")

# Admin tutor management
router.register("admin", TutorAdminViewSet, basename="tutor-admin")

# Availability
router.register("availability", AvailabilityViewSet, basename="availability")

urlpatterns = [
    path("", include(router.urls)),
]
