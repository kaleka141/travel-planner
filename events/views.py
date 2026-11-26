from django.core.paginator import Paginator
from django.db.models import Count, F, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from trips.models import Trip

from .forms import EventFilterForm, EventForm
from .models import Event


def event_list(request):
    """Список активных мероприятий с фильтрацией, сортировкой и пагинацией."""
    form = EventFilterForm(request.GET or None)
    form_valid = form.is_bound and form.is_valid()
    error = None
    trip_id = None
    day_id = None
    query = ""
    sort = "date"

    if form_valid:
        trip = form.cleaned_data.get("trip")
        day = form.cleaned_data.get("day")
        trip_id = trip.pk if trip else None
        day_id = day.pk if day else None
        query = (form.cleaned_data.get("query") or "").strip()
        sort = form.cleaned_data.get("sort") or "date"
    elif form.is_bound:
        error = "Проверьте введённые значения фильтров."

    events_qs = Event.objects.active()
    if form_valid:
        if trip_id:
            events_qs = events_qs.filter(day__trip_id=trip_id)
        if day_id:
            events_qs = events_qs.filter(day_id=day_id)
        if query:
            events_qs = events_qs.filter(
                Q(title__icontains=query) | Q(place__icontains=query)
            )

    events_qs = events_qs.annotate(
        trip_title=F("day__trip__title"),
        day_date=F("day__date"),
    )
    sort_fields = {
        "date": "day__date",
        "trip": "day__trip__title",
        "title": "title",
    }
    events_qs = events_qs.order_by(
        sort_fields.get(sort, "day__date"), "start_time", "id"
    )
    events_qs = events_qs.values(
        "id", "title", "place", "start_time", "trip_title", "day_date",
    )

    paginator = Paginator(events_qs, 5)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "events": page_obj,
        "page_obj": page_obj,
        "form": form,
        "error": error,
        "query": query,
        "sort": sort,
        "selected_trip": trip_id,
        "selected_day": day_id,
    }
    return render(request, "events/event_list.html", context)


def event_detail(request, event_id):
    event = get_object_or_404(
        Event.objects.select_related("day__trip__user"),
        pk=event_id,
    )
    return render(
        request,
        "events/event_detail.html",
        {"event": event},
    )


def statistics(request):
    """Количество активных мероприятий по поездкам (включая пустые)."""
    statistics_data = (
        Trip.objects
        .annotate(
            events_count=Count(
                "days__events",
                filter=Q(days__events__is_cancelled=False),
            ),
            trip_title=F("title"),
        )
        .values("trip_title", "events_count")
        .order_by("-events_count")
    )
    total_active = Event.objects.active().count()
    return render(
        request,
        "events/statistics.html",
        {"statistics": statistics_data, "total_active": total_active},
    )


def event_create(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            day = form.cleaned_data["day"]
            start_time = form.cleaned_data["start_time"]
            # В одно время не может быть двух активных мероприятий
            # одного дня; отменённые не блокируют.
            is_busy = Event.objects.active().filter(
                day=day,
                start_time=start_time,
            ).exists()
            if is_busy:
                form.add_error(
                    None,
                    "В этот день уже запланировано мероприятие "
                    "на выбранное время.",
                )
            else:
                form.save()
                return redirect("events:list")
    else:
        form = EventForm()
    return render(request, "events/event_form.html", {"form": form})


def event_update(request, event_id):
    event = get_object_or_404(Event.objects.active(), pk=event_id)
    if request.method == "POST":
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            day = form.cleaned_data["day"]
            start_time = form.cleaned_data["start_time"]
            # Исключаем редактируемое мероприятие из проверки занятости.
            is_busy = (
                Event.objects
                .active()
                .filter(day=day, start_time=start_time)
                .exclude(pk=event.pk)
                .exists()
            )
            if is_busy:
                form.add_error(
                    None,
                    "В этот день уже запланировано мероприятие "
                    "на выбранное время.",
                )
            else:
                form.save()
                return redirect("events:detail", event_id=event.pk)
    else:
        form = EventForm(instance=event)
    return render(
        request,
        "events/event_form.html",
        {"form": form, "event": event},
    )


@require_POST
def event_cancel(request, event_id):
    """Отмена мероприятия через POST-запрос."""
    event = get_object_or_404(Event.objects.active(), pk=event_id)
    event.cancel()
    return redirect("events:list")
