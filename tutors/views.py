from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, AllowAny

from accounts.models import TutorProfile
from .models import Availability
from .serializers import TutorPublicSerializer, AvailabilitySerializer


# -----------------------
# PUBLIC LIST (approved tutors)
# -----------------------
class TutorListViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TutorProfile.objects.filter(status="approved")
    serializer_class = TutorPublicSerializer
    permission_classes = [AllowAny]


# -----------------------
# ADMIN VIEWSET
# -----------------------
class TutorAdminViewSet(viewsets.ViewSet):
    permission_classes = [IsAdminUser]

    def list(self, request):
        tutors = TutorProfile.objects.all()
        serializer = TutorPublicSerializer(tutors, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        """GET /admin/<id>/ el detalle (por si lo necesitas)"""
        try:
            tutor = TutorProfile.objects.get(pk=pk)
        except TutorProfile.DoesNotExist:
            return Response({"detail": "Tutor no encontrado"}, status=404)

        serializer = TutorPublicSerializer(tutor)
        return Response(serializer.data)

    # -----------------------
    # APPROVE
    # -----------------------
    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        try:
            tutor = TutorProfile.objects.get(pk=pk)
        except TutorProfile.DoesNotExist:
            return Response({"detail": "Tutor no encontrado"}, status=404)

        tutor.status = "approved"
        tutor.save()
        return Response({"message": "Tutor aprobado"}, status=200)

    # -----------------------
    # REJECT
    # -----------------------
    @action(detail=True, methods=["post"])
    def reject(self, request, pk=None):
        try:
            tutor = TutorProfile.objects.get(pk=pk)
        except TutorProfile.DoesNotExist:
            return Response({"detail": "Tutor no encontrado"}, status=404)

        tutor.status = "rejected"
        tutor.save()
        return Response({"message": "Tutor rechazado"}, status=200)

    # -----------------------
    # DELETE PROFILE
    # -----------------------
    def destroy(self, request, pk=None):
        try:
            tutor = TutorProfile.objects.get(pk=pk)
        except TutorProfile.DoesNotExist:
            return Response({"detail": "Tutor no encontrado"}, status=404)

        tutor.delete()
        return Response({"message": "Tutor eliminado"}, status=204)


# -----------------------
# AVAILABILITY CRUD
# -----------------------
class AvailabilityViewSet(viewsets.ModelViewSet):
    queryset = Availability.objects.all()
    serializer_class = AvailabilitySerializer
