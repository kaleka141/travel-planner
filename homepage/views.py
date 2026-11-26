from django.shortcuts import render


def index(request):
    return render(request, "homepage/index.html")


def page_not_found(request, exception):
    """Кастомная страница ошибки 404 (обработчик handler404)."""
    return render(request, "404.html", status=404)
