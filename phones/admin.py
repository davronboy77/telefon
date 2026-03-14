from django.contrib import admin
from .models import Phone


@admin.register(Phone)
class PhoneAdmin(admin.ModelAdmin):

    list_display = (
        "modeli",
        "xotirasi",
        "rangi",
        "narxi",
        "retinggi"
    )

    search_fields = (
        "modeli",
        "rangi",
    )

    list_filter = (
        "rangi",
        "xotirasi"
    )

    ordering = ("narxi",)

    fieldsets = (
        ("Telefon ma'lumotlari", {
            "fields": (
                "rasm",
                "modeli",
                "xotirasi",
                "rangi",
            )
        }),

        ("Qo'shimcha", {
            "fields": (
                "narxi",
                "retinggi",
                "kament"
            )
        }),
    )