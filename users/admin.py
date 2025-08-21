from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser

    list_display = ("username", "email", "role", "is_verified", "is_staff", "is_active")

    list_filter = ("role", "is_verified", "is_staff", "is_active")

    fieldsets = (
        (None, {"fields": ("username", "email", "password", "role", "is_verified")}),
        ("Permissions", {"fields": ("is_staff", "is_active", "is_superuser", "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "email", "role", "password1", "password2", "is_verified" ,"is_staff",  "is_active"),
        }),
    )
    ordering = ("username",)
    search_fields = ("username", "email")
    

admin.site.register(CustomUser, CustomUserAdmin)
