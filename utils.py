"""Вспомогательные функции безопасного ввода (ПР2).

Некорректный ввод не завершает программу аварийно:
запрос повторяется, пока значение не будет корректным.
"""
from datetime import date, datetime, time


def input_str(prompt: str) -> str:
    """Запросить непустую строку."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Значение не должно быть пустым.")


def input_int(prompt: str) -> int:
    """Запросить целое число."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Введите целое число.")


def input_date(prompt: str) -> date:
    """Запросить дату в формате ДД.ММ.ГГГГ."""
    while True:
        try:
            return datetime.strptime(
                input(prompt).strip(), "%d.%m.%Y"
            ).date()
        except ValueError:
            print("Введите дату в формате ДД.ММ.ГГГГ.")


def input_time(prompt: str) -> time:
    """Запросить время в формате ЧЧ:ММ."""
    while True:
        try:
            return datetime.strptime(
                input(prompt).strip(), "%H:%M"
            ).time()
        except ValueError:
            print("Введите время в формате ЧЧ:ММ.")
