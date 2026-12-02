from django.views.generic import DetailView, ListView

from events.models import Event
from mixins import DataMixin

from .models import Day


class DayDetailView(DataMixin, DetailView):
    """Карточка дня со списком мероприятий."""

    model = Day
    template_name = "days/day_detail.html"
    context_object_name = "day"
    pk_url_kwarg = "day_id"
    title = "День поездки"

    def get_queryset(self):
        return Day.objects.select_related("trip__user")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["events"] = self.object.events.order_by("start_time", "id")
        return context


class FreeDaysView(DataMixin, ListView):
    """Дни, в которых нет активных мероприятий.

    Отменённые мероприятия день не занимают.
    """

    model = Day
    template_name = "days/free_days.html"
    context_object_name = "days"
    title = "Свободные дни"

    def get_queryset(self):
        booked_day_ids = (
            Event.objects
            .filter(is_cancelled=False)
            .values_list("day_id", flat=True)
        )
        return (
            Day.objects
            .select_related("trip")
            .exclude(pk__in=booked_day_ids)
            .order_by("date", "id")
        )
