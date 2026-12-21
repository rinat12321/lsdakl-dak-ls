def calc_avg(numbers: list[int | float]) -> float:
    """
    Вычисляет среднее арифметическое элементов списка чисел.

    Args:
        numbers (list[int | float]): Список целых или вещественных чисел.

    Returns:
        float: Среднее арифметическое чисел или 0.0, если список пуст.
    """
    if not numbers:
        return 0.0

    return sum(numbers) / len(numbers)


def fmt_fio(parts: list[str], capitalize: bool = True) -> str:
    """
    Объединяет части ФИО в одну строку с возможностью форматирования регистра.

    Args:
        parts (list[str]): Список строк, содержащий фамилию, имя и отчество.
        capitalize (bool): Если True, приводит каждое слово к заглавной букве. По умолчанию True.

    Returns:
        str: Отформатированная строка с ФИО.
    """
    fio = " ".join(parts)

    if capitalize:
        return fio.title()

    return fio


def filter_scores(data_dict: dict[str, int | float], min_value: int | float) -> dict[str, int | float]:
    """
    Фильтрует словарь оценок, оставляя только значения не ниже заданного порога.

    Args:
        data_dict (dict[str, int | float]): Словарь, где ключ — предмет, а значение — оценка.
        min_value (int | float): Минимальное пороговое значение для отбора.

    Returns:
        dict[str, int | float]: Новый словарь с отфильтрованными записями.
    """
    result: dict[str, int | float] = {}

    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value

    return result


# Примеры выполнения
print(calc_avg([10, 20, 30, 40]))

print(fmt_fio(["петров", "иван", "сергеевич"]))
print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))

scores = {"math": 95, "history": 78, "english": 88, "art": 92}
print(filter_scores(scores, 90))
