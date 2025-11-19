from rest_framework import serializers
from accounts.serializers import UserSerializer
from accounts.models import TutorProfile
from .models import Availability

class AvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Availability
        fields = "__all__"


class TutorPublicSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    availabilities = AvailabilitySerializer(many=True, read_only=True)

    class Meta:
        model = TutorProfile
        fields = (
            "id",
            "user",
            "specialty",
            "experience",
            "education_level",
            "subjects",
            "bio",
            "modality",
            "hourly_rate",
            "status",
            "rating",
            "review_count",
            "address",
            "lat",
            "lng",
            "availabilities",
        )
