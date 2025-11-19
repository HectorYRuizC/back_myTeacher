from django.contrib import admin
from .models import User, TutorProfile, StudentProfile
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

class UserAdmin(BaseUserAdmin):
    list_display = ("email","full_name","role","is_staff")
    search_fields = ("email","full_name")
    ordering = ("email",)
    fieldsets = (
        (None, {"fields": ("email","password")}),
        ("Personal", {"fields": ("full_name","phone","role")}),
        ("Permisos", {"fields": ("is_active","is_staff","is_superuser")}),
    )
    add_fieldsets = (
        (None, {"classes": ("wide",), "fields": ("email","full_name","password1","password2","role")}),
    )

admin.site.register(User, UserAdmin)
admin.site.register(TutorProfile)
admin.site.register(StudentProfile)
