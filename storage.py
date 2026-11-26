"""Загрузка и сохранение данных проекта в JSON-файлах (ПР2).

JSON — формат хранения: объекты предметной области сохраняются
идентификаторами связанных записей (trip_id, day_id), а при загрузке
восстанавливаются ссылки на объекты (ПР3).
"""
import json
import os
from typing import List

from models import Day, Event, Trip, User
from models.days import find_day_by_id
from models.trips import find_trip_by_id
from models.users import find_user_by_id

DATA_DIR = "data"


def _path(filename: str) -> str:
    return os.path.join(DATA_DIR, filename)


def _load(filename: str) -> list:
    """Прочитать JSON-файл. Отсутствие файла — пустой список."""
    path = _path(filename)
    if not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, ValueError):
        raise ValueError(f"Некорректный JSON-файл: {path}")


def _save(filename: str, data: list) -> None:
    with open(_path(filename), "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def load_users() -> List[User]:
    return [User.from_data(row) for row in _load("users.json")]


def save_users(users: List[User]) -> None:
    _save("users.json", [
        {"id": user.id, "name": user.name, "email": user.email}
        for user in users
    ])


def load_trips(users: List[User]) -> List[Trip]:
    trips = []
    for row in _load("trips.json"):
        user = find_user_by_id(users, row["user_id"])
        if user is None:
            raise ValueError(
                f"Поездка {row['id']}: пользователь "
                f"{row['user_id']} не найден"
            )
        trips.append(Trip.from_data(row, user))
    return trips


def save_trips(trips: List[Trip]) -> None:
    _save("trips.json", [
        {
            "id": trip.id,
            "user_id": trip.user.id,
            "title": trip.title,
            "destination": trip.destination,
            "start_date": trip.start_date.isoformat(),
            "end_date": trip.end_date.isoformat(),
            "description": trip.description,
        }
        for trip in trips
    ])


def load_days(trips: List[Trip]) -> List[Day]:
    days = []
    for row in _load("days.json"):
        trip = find_trip_by_id(trips, row["trip_id"])
        if trip is None:
            raise ValueError(
                f"День {row['id']}: поездка {row['trip_id']} не найдена"
            )
        days.append(Day.from_data(row, trip))
    return days


def save_days(days: List[Day]) -> None:
    _save("days.json", [
        {
            "id": day.id,
            "trip_id": day.trip.id,
            "date": day.date.isoformat(),
            "notes": day.notes,
        }
        for day in days
    ])


def load_events(days: List[Day]) -> List[Event]:
    events = []
    for row in _load("events.json"):
        day = find_day_by_id(days, row["day_id"])
        if day is None:
            raise ValueError(
                f"Мероприятие {row['id']}: день {row['day_id']} не найден"
            )
        events.append(Event.from_data(row, day))
    return events


def save_events(events: List[Event]) -> None:
    _save("events.json", [
        {
            "id": event.id,
            "day_id": event.day.id,
            "title": event.title,
            "place": event.place,
            "start_time": event.start_time.isoformat(),
            "is_cancelled": event.is_cancelled,
        }
        for event in events
    ])
