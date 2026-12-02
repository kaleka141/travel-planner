from django.shortcuts import render
from django.views.generic import TemplateView

from mixins import DataMixin


class IndexView(DataMixin, TemplateView):
    """Главная страница (ПР13: статичная страница на TemplateView)."""

    template_name = "homepage/index.html"
    title = "Главная"


def page_not_found(request, exception):
    """Кастомная страница ошибки 404 (обработчик handler404)."""
    return render(request, "404.html", status=404)
