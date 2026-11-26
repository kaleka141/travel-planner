from django.contrib import admin

from events.models import Event

from .models import Day


class EventInline(admin.TabularInline):
    """Мероприятия дня прямо в карточке дня."""

    model = Event
    fields = ("title", "place", "start_time", "is_cancelled")
    extra = 0
    can_delete = False


@admin.register(Day)
class DayAdmin(admin.ModelAdmin):
    list_display = ("id", "trip", "date", "notes")
    list_display_links = ("date",)
    search_fields = ("trip__title", "notes")
    list_filter = ("date", "trip")
    ordering = ("date",)
    list_per_page = 20
    date_hierarchy = "date"
    list_select_related = ("trip",)
    readonly_fields = ("id",)
    inlines = (EventInline,)
