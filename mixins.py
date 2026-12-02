"""Классы-примеси для классовых представлений проекта (ПР13, ПР14)."""

from django.core.exceptions import PermissionDenied


class DataMixin:
    """Унифицирует рутинные операции представлений.

    Атрибуты класса-представления:
    title — заголовок страницы, попадает в контекст шаблона;
    paginate_by — число объектов на странице (по умолчанию 10,
    переопределяется в конкретном представлении).
    """

    title = None
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = self.title
        return context


class OwnerOrAnonymousMixin:
    """Ограничивает доступ к объекту по принадлежности владельцу (ПР14).

    Анонимным пользователям объект доступен (публичный просмотр),
    авторизованным — только владельцу (путь к владельцу задаётся
    атрибутом owner_path, например "user" или "day.trip.user").
    Разрешение trips.can_view_all_trips открывает доступ ко всем.
    """

    owner_path = "user"

    def _get_owner(self, obj):
        owner = obj
        for part in self.owner_path.split("."):
            owner = getattr(owner, part)
        return owner

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        user = self.request.user
        if user.is_authenticated and not user.has_perm(
            "trips.can_view_all_trips",
        ):
            if self._get_owner(obj) != user:
                raise PermissionDenied
        return obj
