from django.db import models


class Day(models.Model):
    """День поездки. Содержит запланированные мероприятия."""

    trip = models.ForeignKey(
        "trips.Trip",
        on_delete=models.CASCADE,
        related_name="days",
        verbose_name="Поездка",
    )
    date = models.DateField(
        verbose_name="Дата дня",
    )
    notes = models.TextField(
        blank=True,
        verbose_name="Заметки",
    )

    def __str__(self):
        return f"{self.date:%d.%m.%Y} — {self.trip.title}"

    class Meta:
        ordering = ["date", "pk"]
        verbose_name = "День поездки"
        verbose_name_plural = "Дни поездок"
