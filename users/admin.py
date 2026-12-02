from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Пользовательская модель на основе AbstractUser (ПР14)."""

    list_display = (
        "id", "username", "name", "email", "is_staff", "is_active",
    )
    list_display_links = ("username",)
    search_fields = ("username", "name", "email")
    ordering = ("name", "username")
    list_per_page = 20
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Профиль", {"fields": ("name",)}),
    )
