from rest_framework import viewsets
from .models import TutoringSession
from .serializers import TutoringSessionSerializer
from rest_framework.permissions import IsAuthenticated

class TutoringSessionViewSet(viewsets.ModelViewSet):
    queryset = TutoringSession.objects.all()
    serializer_class = TutoringSessionSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        # sólo el estudiante crea con él mismo como student
        serializer.save()

