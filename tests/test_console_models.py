"""Тесты объектной модели консольной версии (ПР3)."""
from datetime import date, time

from models import Day, Event, Trip, User
from models.days import add_day, days_of_trip, free_days
from models.events import cancel_event, create_event, is_time_available
from models.trips import add_trip, find_trip, sort_trips
from models.users import add_user, find_user


def make_user() -> User:
    return User(1, "Иван Петров", "ivan@example.com")


def make_trip(user: User) -> Trip:
    return Trip(
        1, user, "Отпуск в Сочи", "Сочи",
        date(2026, 7, 10), date(2026, 7, 17),
    )


def test_user_creation():
    user = make_user()
    assert user.id == 1
    assert user.name == "Иван Петров"
    assert "ivan@example.com" in str(user)


def test_trip_creation_and_links():
    user = make_user()
    trip = make_trip(user)
    assert trip.user is user
    assert trip.destination == "Сочи"


def test_find_user_by_name_and_email():
    users = [make_user()]
    assert find_user(users, "иван")
    assert find_user(users, "example.com")
    assert not find_user(users, "петрова")


def test_find_trip_by_destination():
    trips = [make_trip(make_user())]
    assert find_trip(trips, "сочи")
    assert not find_trip(trips, "казань")


def test_sort_trips_by_start_date():
    user = make_user()
    later = Trip(2, user, "Позже", "Казань",
                 date(2026, 8, 1), date(2026, 8, 2))
    earlier = Trip(1, user, "Раньше", "Сочи",
                   date(2026, 7, 1), date(2026, 7, 5))
    assert sort_trips([later, earlier])[0].title == "Раньше"


def test_add_day_and_days_of_trip():
    trip = make_trip(make_user())
    days = []
    add_day(days, trip, date(2026, 7, 10), "Прибытие")
    add_day(days, trip, date(2026, 7, 11))
    assert len(days_of_trip(days, trip.id)) == 2
    assert not days_of_trip(days, 999)


def test_time_conflict_and_cancel():
    trip = make_trip(make_user())
    day = Day(1, trip, date(2026, 7, 10))
    events = []
    created = create_event(events, day, "Экскурсия", "Центр", time(10, 0))
    assert created is not None
    # В то же время второе активное мероприятие создать нельзя.
    assert create_event(events, day, "Ужин", "Ресторан", time(10, 0)) is None
    assert not is_time_available(events, day, time(10, 0))
    # После отмены время освобождается.
    assert cancel_event(events, created.id)
    assert is_time_available(events, day, time(10, 0))


def test_free_days_ignore_cancelled_events():
    trip = make_trip(make_user())
    day_busy = Day(1, trip, date(2026, 7, 10))
    day_free = Day(2, trip, date(2026, 7, 11))
    events = [
        Event(1, day_busy, "Экскурсия", "", time(10, 0)),
        Event(2, day_free, "Ужин", "", time(19, 0), is_cancelled=True),
    ]
    free = free_days([day_busy, day_free], events)
    assert [day.id for day in free] == [2]
