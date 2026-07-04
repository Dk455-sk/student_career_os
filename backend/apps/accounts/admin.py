from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

# Register your models here.
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display=(
        "email",
        "is_varified",
        "is_active",
        "is_staff",
        "created_at",
    )

    list_filter=(
        "is_varified",
        "is_active",
        "is_staff",
    )

    search_fields=("email",)
    ordering=("-created_at",)
    readonly_fields=(
        "created_at",
        "updated_at",
    )

    fieldsets=(
        (
            "Authentication",
            {
                "fields":("email","password",)
            },
        ),
    (
        "Permissions",
        {
            "fields":(
                "is_active",
                "is_varified",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            )
        },
    ),
    (
        "Timestamps",
        {
            "fields":(
                "created_at",
                "updated_at",

            )
        },
    ),

    )

    add_fieldsets=(
        (
            None,
            {
                "classess":("wide",),
                "fields":(
                    "email",
                    "password",
                    "password2",
                    "is_active",
                    "is_staff",
                ),
            },
        ),
    )