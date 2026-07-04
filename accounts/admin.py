from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, CandidateProfile


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        "username",
        "email",
        "role",
        "is_staff",
        "is_active",
    )

    list_filter = (
        "role",
        "is_staff",
        "is_active",
    )

    search_fields = (
        "username",
        "email",
    )


@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "phone",
        "city",
    )

    search_fields = (
        "user__username",
        "user__email",
        "city",
    )