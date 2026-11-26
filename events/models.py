from django.db import models


class EventQuerySet(models.QuerySet):
    """Набор запросов для работы с мероприятиями."""

    def active(self):
        """Только активные (не отменённые) мероприятия."""
        return self.filter(is_cancelled=False)

    def cancelled(self):
        """Только отменённые мероприятия."""
        return self.filter(is_cancelled=True)


class EventManager(models.Manager.from_queryset(EventQuerySet)):
    """Менеджер модели Event с методами active() и cancelled()."""


class Event(models.Model):
    """Мероприятие, запланированное в конкретный день поездки."""

    day = models.ForeignKey(
        "days.Day",
        on_delete=models.CASCADE,
        related_name="events",
        verbose_name="День",
    )
    title = models.CharField(
        max_length=200,
        verbose_name="Название мероприятия",
    )
    place = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="Место",
    )
    start_time = models.TimeField(
        verbose_name="Время начала",
    )
    is_cancelled = models.BooleanField(
        default=False,
        verbose_name="Отменено",
    )

    objects = EventManager()

    def cancel(self):
        """Отменить мероприятие, сохранив запись в истории."""
        self.is_cancelled = True
        self.save(update_fields=["is_cancelled"])

    def __str__(self):
        return (
            f"{self.title} — {self.day.date:%d.%m.%Y} "
            f"{self.start_time:%H:%M}"
        )

    class Meta:
        ordering = ["day__date", "start_time", "pk"]
        verbose_name = "Мероприятие"
        verbose_name_plural = "Мероприятия"
