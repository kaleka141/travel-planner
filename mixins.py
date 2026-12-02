"""Классы-примеси для классовых представлений проекта (ПР13)."""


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
