"""Класс Trip и функции работы с коллекцией поездок (ПР3)."""
from datetime import date
from typing import List, Optional

from .users import User


class Trip:
    """Поездка пользователя."""

    def __init__(
        self,
        trip_id: int,
        user: User,
        title: str,
        destination: str,
        start_date: date,
        end_date: date,
        description: str = "",
    ) -> None:
        self.id = trip_id
        self.user = user
        self.title = title
        self.destination = destination
        self.start_date = start_date
        self.end_date = end_date
        self.description = description

    def __str__(self) -> str:
        return (
            f"{self.title} — {self.destination} "
            f"({self.start_date:%d.%m.%Y}–{self.end_date:%d.%m.%Y})"
        )

    @classmethod
    def from_data(cls, data: dict, user: User) -> "Trip":
        """Создать поездку из словаря данных JSON."""
        return cls(
            trip_id=data["id"],
            user=user,
            title=data["title"],
            destination=data["destination"],
            start_date=date.fromisoformat(data["start_date"]),
            end_date=date.fromisoformat(data["end_date"]),
            description=data.get("description", ""),
        )


def add_trip(
    trips: List[Trip],
    user: User,
    title: str,
    destination: str,
    start_date: date,
    end_date: date,
    description: str = "",
) -> Trip:
    """Создать объект Trip и добавить его в коллекцию."""
    trip_id = max((trip.id for trip in trips), default=0) + 1
    trip = Trip(
        trip_id, user, title.strip(), destination.strip(),
        start_date, end_date, description.strip(),
    )
    trips.append(trip)
    return trip


def find_trip(trips: List[Trip], query: str) -> List[Trip]:
    """Найти поездки по названию или направлению."""
    query = query.strip().lower()
    return [
        trip for trip in trips
        if query in trip.title.lower() or query in trip.destination.lower()
    ]


def find_trip_by_id(trips: List[Trip], trip_id: int) -> Optional[Trip]:
    """Найти поездку по идентификатору."""
    for trip in trips:
        if trip.id == trip_id:
            return trip
    return None


def sort_trips(trips: List[Trip]) -> List[Trip]:
    """Отсортировать поездки по дате начала."""
    return sorted(trips, key=lambda trip: (trip.start_date, trip.id))


def show_trips(trips: List[Trip]) -> None:
    """Вывести список поездок."""
    if not trips:
        print("Поездки не найдены.")
        return
    for trip in trips:
        print(f"  {trip.id}. {trip} — {trip.user.name}")
