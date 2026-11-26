"""TravelPlan: начальный сценарий (ПР1).

Проверка возможности запланировать мероприятие в день поездки.
Переработан в полноценное консольное приложение на ПР2–ПР3 (main.py).
Запуск: python pr1_scenario.py
"""

trip_title = "Отпуск в Сочи"
destination = "Сочи"
day_date = "10.07.2026"
has_active_event_at_time = False


def get_event_status(is_busy):
    """Вернуть текстовый статус времени дня."""
    if is_busy:
        return "Время занято активным мероприятием"
    return "Время свободно для планирования"


print(f"Поездка: {trip_title}")
print(f"Направление: {destination}")
print(f"День: {day_date}")
print(get_event_status(has_active_event_at_time))
