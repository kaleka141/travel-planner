import sqlite3

# Исходная база данных проекта (создана в ПР7).
DB_PATH = "data/travel_planner.sqlite"


def get_connection():
    """Создать подключение к исходной базе SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
