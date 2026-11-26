"""Создание демонстрационной исходной базы ПР7.

Выполняется только если у вас ещё нет своей data/travel_planner.sqlite
(тогда замените этот файл на свою базу из ПР7).

Запуск из корня проекта:
    python db/create_demo_source_db.py
"""
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SOURCE_DB = BASE_DIR / "data" / "travel_planner.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS trips (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    destination TEXT NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT NOT NULL,
    description TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
CREATE TABLE IF NOT EXISTS days (
    id INTEGER PRIMARY KEY,
    trip_id INTEGER NOT NULL,
    date TEXT NOT NULL,
    notes TEXT,
    FOREIGN KEY (trip_id) REFERENCES trips(id)
);
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY,
    day_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    place TEXT,
    start_time TEXT NOT NULL,
    is_cancelled INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (day_id) REFERENCES days(id)
);
"""

USERS = [
    (1, "Иван Петров", "ivan@example.com"),
    (2, "Анна Смирнова", "anna@example.com"),
    (3, "Ольга Кузнецова", "olga@example.com"),
]

TRIPS = [
    (1, 1, "Отпуск в Сочи", "Сочи", "2026-07-10", "2026-07-17",
     "Пляжный отдых и походы в горы"),
    (2, 1, "Выходные в Казани", "Казань", "2026-08-14", "2026-08-16", ""),
    (3, 2, "Тур по Золотому кольцу", "Золотое кольцо",
     "2026-09-05", "2026-09-12", "Суздаль, Владимир, Ярославль"),
]

DAYS = [
    (1, 1, "2026-07-10", "Прибытие, заселение"),
    (2, 1, "2026-07-11", "Пляжный день"),
    (3, 1, "2026-07-12", "Олимпийский парк"),
    (4, 1, "2026-07-13", "Красная Поляна"),
    (5, 2, "2026-08-14", "Кремль и Баумана"),
    (6, 2, "2026-08-15", "Остров-град Свияжск"),
    (7, 3, "2026-09-05", "Суздаль"),
    (8, 3, "2026-09-06", "Владимир"),
]

EVENTS = [
    (1, 1, "Поезд на Роза Хутор", "Роза Хутор", "10:00", 0),
    (2, 2, "Пляжный отдых", "Пляж Ривьера", "11:00", 0),
    (3, 3, "Экскурсия по Олимпийскому парку", "Олимпийский парк",
     "12:00", 0),
    (4, 3, "Вечерний променад", "Набережная", "19:00", 1),
    (5, 4, "Канатная дорога", "Газпром", "09:30", 0),
    (6, 5, "Экскурсия по Кремлю", "Казанский кремль", "10:00", 0),
    (7, 6, "Поездка на Свияжск", "Свияжск", "10:00", 0),
    (8, 7, "Прогулка по Суздалю", "Суздаль", "10:00", 0),
    (9, 8, "Золотые ворота", "Владимир", "10:00", 0),
    (10, 8, "Ужин в ресторане", "Центр", "19:00", 1),
]


def main():
    if SOURCE_DB.exists():
        SOURCE_DB.unlink()
    with sqlite3.connect(SOURCE_DB) as conn:
        conn.executescript(SCHEMA)
        conn.executemany(
            "INSERT INTO users (id, name, email) VALUES (?,?,?)", USERS)
        conn.executemany(
            "INSERT INTO trips (id, user_id, title, destination,"
            " start_date, end_date, description) VALUES (?,?,?,?,?,?,?)",
            TRIPS)
        conn.executemany(
            "INSERT INTO days (id, trip_id, date, notes)"
            " VALUES (?,?,?,?)", DAYS)
        conn.executemany(
            "INSERT INTO events (id, day_id, title, place, start_time,"
            " is_cancelled) VALUES (?,?,?,?,?,?)", EVENTS)
    print(f"Демонстрационная база создана: {SOURCE_DB}")


if __name__ == "__main__":
    main()
