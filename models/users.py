"""Класс User и функции работы с коллекцией пользователей (ПР3)."""
from typing import List, Optional


class User:
    """Пользователь сервиса планирования поездок."""

    def __init__(self, user_id: int, name: str, email: str) -> None:
        self.id = user_id
        self.name = name
        self.email = email

    def __str__(self) -> str:
        return f"{self.name} <{self.email}>"

    @classmethod
    def from_data(cls, data: dict) -> "User":
        """Создать пользователя из словаря данных JSON."""
        return cls(
            user_id=data["id"],
            name=data["name"],
            email=data["email"],
        )


def add_user(users: List[User], name: str, email: str) -> User:
    """Создать объект User и добавить его в коллекцию."""
    user_id = max((user.id for user in users), default=0) + 1
    user = User(user_id, name.strip(), email.strip())
    users.append(user)
    return user


def find_user(users: List[User], query: str) -> List[User]:
    """Найти пользователей по имени или адресу электронной почты."""
    query = query.strip().lower()
    return [
        user for user in users
        if query in user.name.lower() or query in user.email.lower()
    ]


def find_user_by_id(users: List[User], user_id: int) -> Optional[User]:
    """Найти пользователя по идентификатору."""
    for user in users:
        if user.id == user_id:
            return user
    return None


def show_users(users: List[User]) -> None:
    """Вывести список пользователей."""
    if not users:
        print("Пользователи не найдены.")
        return
    for user in users:
        print(f"  {user.id}. {user}")
