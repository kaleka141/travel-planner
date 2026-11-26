"""Перенос данных проекта из JSON-файлов в SQLite (ПР7).

Запуск из корня проекта:
    python -m db.import_json
"""
import json
import sqlite3
from pathlib import Path

from db.database import get_connection

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

USERS_FILE = DATA_DIR / "users.json"
TRIPS_FILE = DATA_DIR / "trips.json"
DAYS_FILE = DATA_DIR / "days.json"
EVENTS_FILE = DATA_DIR / "events.json"


def load_json(path: Path) -> list:
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def import_users(conn: sqlite3.Connection) -> None:
    users = load_json(USERS_FILE)
    conn.executemany(
        "INSERT INTO users (id, name, email) VALUES (?, ?, ?)",
        [(u["id"], u["name"], u["email"]) for u in users],
    )


def import_trips(conn: sqlite3.Connection) -> None:
    trips = load_json(TRIPS_FILE)
    conn.executemany(
        "INSERT INTO trips (id, user_id, title, destination,"
        " start_date, end_date, description) VALUES (?, ?, ?, ?, ?, ?, ?)",
        [
            (
                t["id"], t["user_id"], t["title"], t["destination"],
                t["start_date"], t["end_date"], t.get("description", ""),
            )
            for t in trips
        ],
    )


def import_days(conn: sqlite3.Connection) -> None:
    days = load_json(DAYS_FILE)
    conn.executemany(
        "INSERT INTO days (id, trip_id, date, notes) VALUES (?, ?, ?, ?)",
        [
            (d["id"], d["trip_id"], d["date"], d.get("notes", ""))
            for d in days
        ],
    )


def import_events(conn: sqlite3.Connection) -> None:
    events = load_json(EVENTS_FILE)
    conn.executemany(
        "INSERT INTO events (id, day_id, title, place, start_time,"
        " is_cancelled) VALUES (?, ?, ?, ?, ?, ?)",
        [
            (
                e["id"], e["day_id"], e["title"], e.get("place", ""),
                e["start_time"], int(e.get("is_cancelled", False)),
            )
            for e in events
        ],
    )


def main() -> None:
    conn = get_connection()
    try:
        import_users(conn)
        import_trips(conn)
        import_days(conn)
        import_events(conn)
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
    print("Данные перенесены из JSON в SQLite.")


if __name__ == "__main__":
    main()
