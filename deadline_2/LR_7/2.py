from typing import Any


def build_user_profile(user_id: int, **kwargs: Any) -> dict[str, Any]:
    """
    Формирует словарь с профилем пользователя.

    Args:
        user_id (int): Уникальный идентификатор пользователя.
        **kwargs (Any): Дополнительная информация о пользователе (имя, город и т.д.).

    Returns:
        dict[str, Any]: Объединенный словарь с данными пользователя.
    """
    profile: dict[str, Any] = {"user_id": user_id}
    profile.update(kwargs)
    return profile


profile = build_user_profile(101, name="Анна", status="online", email="anna@example.com")
print(profile)
