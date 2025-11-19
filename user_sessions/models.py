from django.db import models
from accounts.models import User, TutorProfile

class TutoringSession(models.Model):
    student = models.ForeignKey(User, related_name="student_sessions", on_delete=models.CASCADE)
    tutor = models.ForeignKey(TutorProfile, related_name="tutor_sessions", on_delete=models.CASCADE)
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    status = models.CharField(max_length=20, default="scheduled")  # scheduled, cancelled, completed
    notes = models.TextField(blank=True)
