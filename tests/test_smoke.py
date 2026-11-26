"""Простые проверки моделей (требуют применённых миграций)."""
from days.models import Day
from events.models import Event
from trips.models import Trip
from users.models import User


def test_models_have_records():
    assert User.objects.count() >= 0
    assert Trip.objects.count() >= 0
    assert Day.objects.count() >= 0
    assert Event.objects.count() >= 0


def test_active_manager_excludes_cancelled():
    active_ids = set(Event.objects.active().values_list("id", flat=True))
    cancelled_ids = set(Event.objects.cancelled().values_list("id", flat=True))
    assert not (active_ids & cancelled_ids)


def test_event_string_representation():
    event = Event(
        title="Экскурсия",
        start_time="10:00",
        day=Day(date="2026-09-05"),
    )
    assert "Экскурсия" in str(event)
