"""Класс Day и функции работы с днями поездок (ПР3)."""
from datetime import date
from typing import TYPE_CHECKING, List, Optional

from .trips import Trip

if TYPE_CHECKING:
    from .events import Event


class Day:
    """День поездки. Содержит запланированные мероприятия."""

    def __init__(
        self,
        day_id: int,
        trip: Trip,
        date: date,
        notes: str = "",
    ) -> None:
        self.id = day_id
        self.trip = trip
        self.date = date
        self.notes = notes

    def __str__(self) -> str:
        return f"{self.date:%d.%m.%Y} — {self.trip.title}"

    @classmethod
    def from_data(cls, data: dict, trip: Trip) -> "Day":
        """Создать день из словаря данных JSON."""
        return cls(
            day_id=data["id"],
            trip=trip,
            date=date.fromisoformat(data["date"]),
            notes=data.get("notes", ""),
        )


def add_day(days: List[Day], trip: Trip, day_date: date,
            notes: str = "") -> Day:
    """Создать объект Day и добавить его в коллекцию."""
    day_id = max((day.id for day in days), default=0) + 1
    day = Day(day_id, trip, day_date, notes.strip())
    days.append(day)
    return day


def find_day_by_id(days: List[Day], day_id: int) -> Optional[Day]:
    """Найти день по идентификатору."""
    for day in days:
        if day.id == day_id:
            return day
    return None


def days_of_trip(days: List[Day], trip_id: int) -> List[Day]:
    """Получить дни конкретной поездки, отсортированные по дате."""
    return sorted(
        (day for day in days if day.trip.id == trip_id),
        key=lambda day: (day.date, day.id),
    )


def free_days(days: List[Day], events: List["Event"]) -> List[Day]:
    """Дни без активных мероприятий (отменённые не занимают день)."""
    booked_ids = {
        event.day.id
        for event in events
        if not event.is_cancelled
    }
    return [
        day for day in sorted(days, key=lambda d: (d.date, d.id))
        if day.id not in booked_ids
    ]


def show_days(days: List[Day]) -> None:
    """Вывести список дней."""
    if not days:
        print("Дни не найдены.")
        return
    for day in days:
        print(f"  {day.id}. {day}" + (f" — {day.notes}" if day.notes else ""))
