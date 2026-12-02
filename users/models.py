from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Пользователь сервиса планирования поездок (ПР14).

    Модель наследует встроенную AbstractUser Django: логин, пароль,
    электронная почта, признаки персонала и активности. Поле name —
    отображаемое имя пользователя в предметной области проекта.
    """

    name = models.CharField(
        max_length=200,
        verbose_name="Имя пользователя",
    )

    def __str__(self):
        return self.name or self.username

    class Meta:
        ordering = ["name", "username"]
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
