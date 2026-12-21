from typing import Any


def format_report(report_title: str, *data: str, **properties: Any) -> None:
    """
    Выводит в консоль структурированный отчет с данными и метаданными.

    Args:
        report_title (str): Заголовок отчета.
        *data (str): Произвольное количество строк с пунктами отчета.
        **properties (Any): Произвольные метаданные отчета (автор, дата и др.).
    """
    print(f"--- Отчет: {report_title} ---")
    print("Данные:")
    for item in data:
        print(f" - {item}")

    print("\nСвойства:")
    for key, value in properties.items():
        print(f" - {key}: {value}")
    print("-" * 30)


format_report(
    "Ежедневный отчет",
    "Продажи выросли на 10%",
    "Новых клиентов: 5",
    author="Сидоров А.В.",
    date="2025-11-04"
)
