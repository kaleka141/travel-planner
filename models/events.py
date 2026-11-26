"""Класс Event и функции работы с мероприятиями (ПР3)."""
from datetime import time
from typing import List, Optional

from .days import Day


class Event:
    """Мероприятие, запланированное в конкретный день поездки."""

    def __init__(
        self,
        event_id: int,
        day: Day,
        title: str,
        place: str,
        start_time: time,
        is_cancelled: bool = False,
    ) -> None:
        self.id = event_id
        self.day = day
        self.title = title
        self.place = place
        self.start_time = start_time
        self.is_cancelled = is_cancelled

    def cancel(self) -> None:
        """Отменить мероприятие, сохранив запись в истории."""
        self.is_cancelled = True

    def __str__(self) -> str:
        status = "отменено" if self.is_cancelled else "активно"
        return (
            f"{self.start_time:%H:%M} — {self.title} "
            f"({self.day.date:%d.%m.%Y}) [{status}]"
        )

    @classmethod
    def from_data(cls, data: dict, day: Day) -> "Event":
        """Создать мероприятие из словаря данных JSON."""
        return cls(
            event_id=data["id"],
            day=day,
            title=data["title"],
            place=data.get("place", ""),
            start_time=time.fromisoformat(data["start_time"]),
            is_cancelled=bool(data.get("is_cancelled", False)),
        )


def is_time_available(
    events: List[Event],
    day: Day,
    start_time: time,
) -> bool:
    """Свободно ли время дня (нет активного мероприятия на это время)."""
    for event in events:
        if (
            event.day.id == day.id
            and event.start_time == start_time
            and not event.is_cancelled
        ):
            return False
    return True


def create_event(
    events: List[Event],
    day: Day,
    title: str,
    place: str,
    start_time: time,
) -> Optional[Event]:
    """Создать мероприятие, если время дня свободно."""
    if not is_time_available(events, day, start_time):
        return None
    event_id = max((event.id for event in events), default=0) + 1
    event = Event(
        event_id, day, title.strip(), place.strip(), start_time,
    )
    events.append(event)
    return event


def cancel_event(events: List[Event], event_id: int) -> bool:
    """Найти мероприятие и отменить его. Возвращает успех операции."""
    for event in events:
        if event.id == event_id:
            event.cancel()
            return True
    return False


def show_events(events: List[Event]) -> None:
    """Вывести список мероприятий."""
    if not events:
        print("Мероприятия не найдены.")
        return
    for event in sorted(events, key=lambda e: (e.start_time, e.id)):
        place = f" — {event.place}" if event.place else ""
        print(f"  {event.id}. {event}{place}")
