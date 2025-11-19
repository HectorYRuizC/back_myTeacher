# accounts/models.py
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("El usuario debe tener email")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("role", "admin")
        return self.create_user(email, password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("tutor", "Tutor"),
        ("student", "Student"),
    )
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255, null=True, blank=True)
    phone = models.CharField(max_length=30, blank=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

class TutorProfile(models.Model):
    user = models.OneToOneField(User, related_name="tutor_profile", on_delete=models.CASCADE)
    specialty = models.CharField(max_length=255)
    experience = models.CharField(max_length=100)
    education_level = models.CharField(max_length=255)
    subjects = models.TextField(help_text="lista separada por comas")
    bio = models.TextField()
    modality = models.CharField(max_length=50, help_text="online | presencial | both")
    hourly_rate = models.IntegerField()
    status = models.CharField(max_length=20, default="pending")  # pending/approved/rejected
    rating = models.FloatField(default=0)
    review_count = models.IntegerField(default=0)
    address = models.CharField(max_length=255, blank=True)
    lat = models.FloatField(null=True, blank=True)
    lng = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"Tutor: {self.user.email}"

class StudentProfile(models.Model):
    user = models.OneToOneField(User, related_name="student_profile", on_delete=models.CASCADE)
    # puedes extender con más campos luego
    def __str__(self):
        return f"Student: {self.user.email}"
