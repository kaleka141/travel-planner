from django.db.models import Count
from django.views.generic import DetailView, ListView

from mixins import DataMixin

from .models import User


class UserListView(DataMixin, ListView):
    """Список пользователей с количеством поездок."""

    model = User
    template_name = "users/user_list.html"
    context_object_name = "users"
    title = "Пользователи"

    def get_queryset(self):
        return (
            User.objects
            .annotate(trips_count=Count("trips"))
            .order_by("name")
        )


class UserDetailView(DataMixin, DetailView):
    """Карточка пользователя со списком его поездок."""

    model = User
    template_name = "users/user_detail.html"
    context_object_name = "user"
    pk_url_kwarg = "user_id"
    title = "Пользователь"

    def get_queryset(self):
        return User.objects.annotate(trips_count=Count("trips"))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["trips"] = self.object.trips.order_by("start_date")
        return context
