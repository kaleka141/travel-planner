"""Перенос данных из исходной базы ПР7 в ORM-базу Django.

Порядок переноса повторяет зависимости сущностей:
пользователи -> поездки -> дни -> мероприятия.

Запуск из корня проекта:
    python db/import_sqlite_to_orm.py
"""
import os
import sqlite3
import sys
from datetime import date, time
from pathlib import Path

import django
from django.db import transaction

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

SOURCE_DB = BASE_DIR / "data" / "travel_planner.sqlite"

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "tripplanner.settings")
django.setup()

from days.models import Day      # noqa: E402
from events.models import Event  # noqa: E402
from trips.models import Trip    # noqa: E402
from users.models import User    # noqa: E402


def main():
    if not SOURCE_DB.exists():
        raise FileNotFoundError(
            f"Исходная база не найдена: {SOURCE_DB}"
        )

    with sqlite3.connect(SOURCE_DB) as connection:
        connection.row_factory = sqlite3.Row

        users = connection.execute(
            "SELECT id, name, email FROM users ORDER BY id"
        ).fetchall()
        trips = connection.execute(
            "SELECT id, user_id, title, destination, start_date,"
            " end_date, description FROM trips ORDER BY id"
        ).fetchall()
        days = connection.execute(
            "SELECT id, trip_id, date, notes FROM days ORDER BY id"
        ).fetchall()
        events = connection.execute(
            "SELECT id, day_id, title, place, start_time,"
            " is_cancelled FROM events ORDER BY id"
        ).fetchall()

    with transaction.atomic():
        for row in users:
            # Логин формируется из локальной части почты (ПР14):
            # ivan@example.com -> ivan.
            username = row["email"].split("@")[0]
            user, _ = User.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "username": username,
                    "name": row["name"],
                    "email": row["email"],
                },
            )
            # Демо-пароль для проверки пользовательских сценариев.
            user.set_password("travel123")
            user.save()

        for row in trips:
            Trip.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "user_id": row["user_id"],
                    "title": row["title"],
                    "destination": row["destination"],
                    "start_date": date.fromisoformat(row["start_date"]),
                    "end_date": date.fromisoformat(row["end_date"]),
                    "description": row["description"] or "",
                },
            )

        for row in days:
            Day.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "trip_id": row["trip_id"],
                    "date": date.fromisoformat(row["date"]),
                    "notes": row["notes"] or "",
                },
            )

        for row in events:
            Event.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "day_id": row["day_id"],
                    "title": row["title"],
                    "place": row["place"] or "",
                    "start_time": time.fromisoformat(row["start_time"]),
                    "is_cancelled": bool(row["is_cancelled"]),
                },
            )

    print("Перенос данных завершён.")
    print(f"Пользователей: {User.objects.count()}")
    print(f"Поездок: {Trip.objects.count()}")
    print(f"Дней: {Day.objects.count()}")
    print(f"Мероприятий: {Event.objects.count()}")


if __name__ == "__main__":
    main()
