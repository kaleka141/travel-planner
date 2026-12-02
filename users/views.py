from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count
from django.urls import reverse_lazy
from django.views.generic import (CreateView, DetailView, ListView,
                                  TemplateView, UpdateView)

from mixins import DataMixin

from .forms import ProfileForm, UserRegistrationForm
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


class RegisterView(DataMixin, CreateView):
    """Регистрация пользователя (ПР14).

    После успешной регистрации открывается отдельная
    страница подтверждения (success_url).
    """

    form_class = UserRegistrationForm
    template_name = "users/register.html"
    success_url = reverse_lazy("users:register_done")
    title = "Регистрация"


class RegisterDoneView(DataMixin, TemplateView):
    """Страница успешной регистрации."""

    template_name = "users/register_done.html"
    title = "Регистрация завершена"


class ProfileView(LoginRequiredMixin, DataMixin, TemplateView):
    """Просмотр профиля текущего пользователя."""

    template_name = "users/profile.html"
    title = "Мой профиль"


class ProfileUpdateView(LoginRequiredMixin, DataMixin, UpdateView):
    """Редактирование профиля: только собственного (ПР14)."""

    model = User
    form_class = ProfileForm
    template_name = "users/profile_edit.html"
    title = "Редактирование профиля"

    def get_object(self, queryset=None):
        # Объект не берём из URL — только текущий пользователь.
        return self.request.user

    def get_success_url(self):
        return reverse_lazy("users:profile")
