"""TravelPlan — консольная версия сервиса планов поездок (ПР2–ПР3).

Запуск: python main.py
Данные хранятся в JSON-файлах каталога data/ и сохраняются при выходе.
"""
from typing import List

from models import Day, Event, Trip, User
from models.days import add_day, days_of_trip, free_days, show_days
from models.events import create_event, cancel_event, show_events
from models.trips import add_trip, find_trip, find_trip_by_id, show_trips
from models.users import User as UserModel
from models.users import add_user, find_user, find_user_by_id, show_users
import storage
from utils import input_date, input_int, input_str, input_time

MENU = """=== TravelPlan: планы поездок ===
1. Показать поездки
2. Найти поездку по названию/направлению
3. Показать пользователей
4. Добавить пользователя
5. Добавить поездку
6. Показать дни поездки
7. Добавить день в поездку
8. Показать свободные дни
9. Запланировать мероприятие
10. Отменить мероприятие
11. Показать мероприятия дня
0. Выход
"""


def _pick_trip(trips: List[Trip]) -> Trip:
    show_trips(trips)
    trip_id = input_int("Идентификатор поездки: ")
    trip = find_trip_by_id(trips, trip_id)
    if trip is None:
        raise LookupError("Поездка с таким идентификатором не найдена.")
    return trip


def scenario_add_trip(users: List[User], trips: List[Trip]) -> None:
    show_users(users)
    user_id = input_int("Идентификатор пользователя: ")
    user = find_user_by_id(users, user_id)
    if user is None:
        print("Пользователь не найден.")
        return
    title = input_str("Название поездки: ")
    destination = input_str("Направление: ")
    start_date = input_date("Дата начала (ДД.ММ.ГГГГ): ")
    end_date = input_date("Дата окончания (ДД.ММ.ГГГГ): ")
    if end_date < start_date:
        print("Дата окончания не может быть раньше даты начала.")
        return
    trip = add_trip(
        trips, user, title, destination, start_date, end_date,
        input("Описание (необязательно): ").strip(),
    )
    print(f"Добавлена поездка: {trip}")


def scenario_add_day(days: List[Day], trips: List[Trip]) -> None:
    trip = _pick_trip(trips)
    day = add_day(
        days, trip,
        input_date("Дата дня (ДД.ММ.ГГГГ): "),
        input("Заметки (необязательно): ").strip(),
    )
    print(f"Добавлен день: {day}")


def scenario_create_event(
    days: List[Day],
    events: List[Event],
    trips: List[Trip],
) -> None:
    trip = _pick_trip(trips)
    trip_days = days_of_trip(days, trip.id)
    show_days(trip_days)
    if not trip_days:
        print("У поездки нет дней. Сначала добавьте день (пункт 7).")
        return
    day_id = input_int("Идентификатор дня: ")
    day = next((d for d in trip_days if d.id == day_id), None)
    if day is None:
        print("День не найден в этой поездке.")
        return
    start_time = input_time("Время начала (ЧЧ:ММ): ")
    event = create_event(
        events, day,
        input_str("Название мероприятия: "),
        input("Место (необязательно): ").strip(),
        start_time,
    )
    if event is None:
        print("Это время уже занято активным мероприятием.")
    else:
        print(f"Запланировано мероприятие: {event}")


def scenario_cancel_event(events: List[Event]) -> None:
    show_events(events)
    event_id = input_int("Идентификатор мероприятия: ")
    if cancel_event(events, event_id):
        print("Мероприятие отменено (запись сохранена в истории).")
    else:
        print("Мероприятие не найдено.")


def main() -> None:
    users = storage.load_users()
    trips = storage.load_trips(users)
    days = storage.load_days(trips)
    events = storage.load_events(days)

    actions = {
        "1": lambda: show_trips(trips),
        "2": lambda: show_trips(find_trip(
            trips, input_str("Название или направление: "))),
        "3": lambda: show_users(users),
        "4": lambda: print("Добавлен пользователь:",
                           add_user(users, input_str("Имя: "),
                                    input_str("Электронная почта: "))),
        "5": lambda: scenario_add_trip(users, trips),
        "6": lambda: show_days(days_of_trip(
            days, _pick_trip(trips).id)),
        "7": lambda: scenario_add_day(days, trips),
        "8": lambda: show_days(free_days(days, events)),
        "9": lambda: scenario_create_event(days, events, trips),
        "10": lambda: scenario_cancel_event(events),
        "11": lambda: show_events([
            event for event in events
            if event.day.id == _pick_day(days).id
        ]),
    }

    while True:
        print(MENU)
        choice = input("Выберите действие: ").strip()
        if choice == "0":
            break
        action = actions.get(choice)
        if action is None:
            print("Нет такого пункта меню.")
            continue
        try:
            action()
        except LookupError as error:
            print(error)

    storage.save_users(users)
    storage.save_trips(trips)
    storage.save_days(days)
    storage.save_events(events)
    print("Данные сохранены. До свидания!")


def _pick_day(days: List[Day]) -> Day:
    show_days(days)
    day_id = input_int("Идентификатор дня: ")
    day = next((d for d in days if d.id == day_id), None)
    if day is None:
        raise LookupError("День с таким идентификатором не найден.")
    return day


if __name__ == "__main__":
    main()
