from django.contrib import admin, messages

from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "id", "title", "day", "trip_title",
        "start_time", "is_cancelled",
    )
    list_display_links = ("id",)
    search_fields = ("title", "place", "day__trip__title")
    list_filter = ("is_cancelled", "day__date", "day__trip")
    ordering = ("-day__date", "start_time")
    list_per_page = 20
    list_select_related = ("day", "day__trip")
    readonly_fields = ("id",)
    actions = ("cancel_events", "restore_events")

    @admin.display(description="Поездка", ordering="day__trip__title")
    def trip_title(self, obj):
        return obj.day.trip.title

    @admin.action(description="Отменить выбранные мероприятия")
    def cancel_events(self, request, queryset):
        count = 0
        for event in queryset:
            if not event.is_cancelled:
                event.cancel()
                count += 1
        self.message_user(
            request,
            f"Отменено мероприятий: {count}.",
            messages.SUCCESS,
        )

    @admin.action(description="Вернуть в активные")
    def restore_events(self, request, queryset):
        updated = queryset.update(is_cancelled=False)
        self.message_user(
            request,
            f"Возвращено мероприятий: {updated}.",
            messages.SUCCESS,
        )
