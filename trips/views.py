from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from mixins import DataMixin, OwnerOrAnonymousMixin

from .forms import TripForm
from .models import Trip


class TripListView(DataMixin, ListView):
    """Список поездок с поиском по названию и направлению.

    Авторизованный пользователь видит только свои поездки;
    группа «Менеджеры» (разрешение can_view_all_trips) — все.
    """

    model = Trip
    template_name = "trips/trip_list.html"
    context_object_name = "trips"
    title = "Поездки"

    def get_queryset(self):
        trips_qs = (
            Trip.objects
            .select_related("user")
            .annotate(
                days_count=Count("days", distinct=True),
                events_count=Count(
                    "days__events",
                    filter=Q(days__events__is_cancelled=False),
                    distinct=True,
                ),
            )
            .order_by("start_date", "id")
        )
        user = self.request.user
        if user.is_authenticated and not user.has_perm(
            "trips.can_view_all_trips",
        ):
            trips_qs = trips_qs.filter(user=user)
        query = self.request.GET.get("q", "").strip()
        if query:
            trips_qs = trips_qs.filter(
                Q(title__icontains=query) | Q(destination__icontains=query)
            )
        return trips_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "").strip()
        return context


class TripDetailView(OwnerOrAnonymousMixin, DataMixin, DetailView):
    """Карточка поездки со списком дней и количеством мероприятий."""

    model = Trip
    template_name = "trips/trip_detail.html"
    context_object_name = "trip"
    pk_url_kwarg = "trip_id"
    title = "Поездка"
    owner_path = "user"

    def get_queryset(self):
        return Trip.objects.select_related("user")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["days"] = (
            self.object.days
            .annotate(
                events_count=Count(
                    "events",
                    filter=Q(events__is_cancelled=False),
                ),
            )
            .order_by("date", "id")
        )
        return context


class TripCreateView(LoginRequiredMixin, DataMixin, CreateView):
    """Создание поездки с загрузкой фото.

    Владелец назначается на стороне сервера (ПР14).
    """

    model = Trip
    form_class = TripForm
    template_name = "trips/trip_form.html"
    title = "Новая поездка"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        # Для загрузки файлов CreateView по умолчанию
        # не передаёт request.FILES — добавляем явно.
        kwargs["files"] = self.request.FILES
        return kwargs

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("trips:list")


class TripUpdateView(
    LoginRequiredMixin, OwnerOrAnonymousMixin, DataMixin, UpdateView,
):
    """Редактирование поездки: только владельцем."""

    model = Trip
    form_class = TripForm
    template_name = "trips/trip_form.html"
    context_object_name = "trip"
    pk_url_kwarg = "trip_id"
    title = "Редактирование поездки"
    owner_path = "user"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["files"] = self.request.FILES
        return kwargs

    def get_success_url(self):
        return reverse_lazy("trips:detail", kwargs={"trip_id": self.object.pk})
