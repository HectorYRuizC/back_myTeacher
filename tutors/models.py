from django.db import models
from accounts.models import TutorProfile

class Availability(models.Model):
    tutor = models.ForeignKey(
        TutorProfile,
        related_name="availabilities",
        on_delete=models.CASCADE
    )
    day = models.CharField(max_length=20)
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.tutor.user.full_name} - {self.day} {self.start_time}-{self.end_time}"
