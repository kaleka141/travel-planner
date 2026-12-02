from django.db.models import Count, F, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from mixins import DataMixin
from trips.models import Trip

from .forms import EventFilterForm, EventForm
from .models import Event

SORT_FIELDS = {
    "date": "day__date",
    "trip": "day__trip__title",
    "title": "title",
}

BUSY_TIME_ERROR = (
    "В этот день уже запланировано мероприятие "
    "на выбранное время."
)


def _is_busy(day, start_time, exclude_pk=None):
    """Занято ли время активным мероприятием этого дня."""
    queryset = Event.objects.active().filter(day=day, start_time=start_time)
    if exclude_pk is not None:
        queryset = queryset.exclude(pk=exclude_pk)
    return queryset.exists()


class EventListView(DataMixin, ListView):
    """Список активных мероприятий с фильтрацией, сортировкой и пагинацией."""

    model = Event
    template_name = "events/event_list.html"
    context_object_name = "events"
    paginate_by = 5
    title = "Мероприятия"

    def setup(self, request, *args, **kwargs):
        super().setup(request, *args, **kwargs)
        self.filter_form = EventFilterForm(request.GET or None)
        self.sort = "date"

    def get_queryset(self):
        events_qs = Event.objects.active()
        if self.filter_form.is_bound and self.filter_form.is_valid():
            trip = self.filter_form.cleaned_data.get("trip")
            day = self.filter_form.cleaned_data.get("day")
            query = (self.filter_form.cleaned_data.get("query") or "").strip()
            self.sort = self.filter_form.cleaned_data.get("sort") or "date"
            if trip:
                events_qs = events_qs.filter(day__trip_id=trip.pk)
            if day:
                events_qs = events_qs.filter(day_id=day.pk)
            if query:
                events_qs = events_qs.filter(
                    Q(title__icontains=query) | Q(place__icontains=query)
                )
        return (
            events_qs.annotate(
                trip_title=F("day__trip__title"),
                day_date=F("day__date"),
            )
            .order_by(
                SORT_FIELDS.get(self.sort, "day__date"), "start_time", "id",
            )
            .values(
                "id", "title", "place", "start_time", "trip_title", "day_date",
            )
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        form = self.filter_form
        context["form"] = form
        context["error"] = None
        context["query"] = ""
        context["selected_trip"] = None
        context["selected_day"] = None
        context["sort"] = self.sort
        if form.is_bound and form.is_valid():
            trip = form.cleaned_data.get("trip")
            day = form.cleaned_data.get("day")
            context["query"] = (form.cleaned_data.get("query") or "").strip()
            context["selected_trip"] = trip.pk if trip else None
            context["selected_day"] = day.pk if day else None
        elif form.is_bound:
            context["error"] = "Проверьте введённые значения фильтров."
        return context


class EventDetailView(DataMixin, DetailView):
    """Карточка мероприятия."""

    model = Event
    template_name = "events/event_detail.html"
    context_object_name = "event"
    pk_url_kwarg = "event_id"
    title = "Мероприятие"

    def get_queryset(self):
        return Event.objects.select_related("day__trip__user")


class EventCreateView(DataMixin, CreateView):
    """Создание мероприятия с проверкой занятости времени."""

    model = Event
    form_class = EventForm
    template_name = "events/event_form.html"
    title = "Новое мероприятие"

    def form_valid(self, form):
        day = form.cleaned_data["day"]
        start_time = form.cleaned_data["start_time"]
        # В одно время не может быть двух активных мероприятий
        # одного дня; отменённые не блокируют.
        if _is_busy(day, start_time):
            form.add_error(None, BUSY_TIME_ERROR)
            return self.form_invalid(form)
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("events:list")


class EventUpdateView(DataMixin, UpdateView):
    """Редактирование мероприятия; редактируемое исключается из проверки."""

    model = Event
    form_class = EventForm
    template_name = "events/event_form.html"
    context_object_name = "event"
    pk_url_kwarg = "event_id"
    title = "Редактирование мероприятия"

    def get_queryset(self):
        return Event.objects.select_related("day__trip__user")

    def form_valid(self, form):
        day = form.cleaned_data["day"]
        start_time = form.cleaned_data["start_time"]
        # Исключаем редактируемое мероприятие из проверки занятости.
        if _is_busy(day, start_time, exclude_pk=self.object.pk):
            form.add_error(None, BUSY_TIME_ERROR)
            return self.form_invalid(form)
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            "events:detail", kwargs={"event_id": self.object.pk},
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


@require_POST
def event_cancel(request, event_id):
    """Отмена мероприятия через POST-запрос."""
    event = get_object_or_404(Event.objects.active(), pk=event_id)
    event.cancel()
    return redirect("events:list")
