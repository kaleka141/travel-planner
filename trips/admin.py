from django.contrib import admin

from days.models import Day

from .models import Trip


class DayInline(admin.TabularInline):
    """Дни поездки прямо в карточке поездки."""

    model = Day
    fields = ("date", "notes")
    extra = 0
    can_delete = False


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = (
        "id", "title", "destination", "user",
        "start_date", "end_date",
    )
    list_display_links = ("title",)
    search_fields = ("title", "destination", "user__name")
    list_filter = ("destination", "start_date")
    ordering = ("-start_date",)
    list_per_page = 20
    autocomplete_fields = ("user",)
    readonly_fields = ("id",)
    inlines = (DayInline,)
