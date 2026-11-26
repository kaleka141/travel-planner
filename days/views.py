from django.shortcuts import get_object_or_404, render

from events.models import Event

from .models import Day


def day_detail(request, day_id):
    """Карточка дня со списком мероприятий."""
    day = get_object_or_404(
        Day.objects.select_related("trip__user"),
        pk=day_id,
    )
    events = day.events.order_by("start_time", "id")
    return render(
        request,
        "days/day_detail.html",
        {"day": day, "events": events},
    )


def free_days(request):
    """Дни, в которых нет активных мероприятий.

    Отменённые мероприятия день не занимают.
    """
    booked_day_ids = (
        Event.objects
        .filter(is_cancelled=False)
        .values_list("day_id", flat=True)
    )
    days_list = (
        Day.objects
        .select_related("trip")
        .exclude(pk__in=booked_day_ids)
        .order_by("date", "id")
    )
    return render(
        request,
        "days/free_days.html",
        {"days": days_list},
    )
