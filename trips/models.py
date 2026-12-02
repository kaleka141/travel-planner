from django.db import models


class Trip(models.Model):
    """Поездка пользователя."""

    user = models.ForeignKey(
        "users.User",
        on_delete=models.PROTECT,
        related_name="trips",
        verbose_name="Пользователь",
    )
    title = models.CharField(
        max_length=200,
        verbose_name="Название поездки",
    )
    destination = models.CharField(
        max_length=200,
        verbose_name="Направление",
    )
    start_date = models.DateField(
        verbose_name="Дата начала",
    )
    end_date = models.DateField(
        verbose_name="Дата окончания",
    )
    description = models.TextField(
        blank=True,
        verbose_name="Описание",
    )
    image = models.ImageField(
        upload_to="trips/",
        blank=True,
        null=True,
        verbose_name="Фото",
    )

    def __str__(self):
        return f"{self.title} — {self.destination}"

    class Meta:
        ordering = ["start_date", "pk"]
        verbose_name = "Поездка"
        verbose_name_plural = "Поездки"
        # Пользовательское разрешение (ПР14): управляется через группу
        # «Менеджеры», создание группы — в миграции users.0002.
        permissions = [
            ("can_view_all_trips", "Может видеть поездки всех пользователей"),
        ]
