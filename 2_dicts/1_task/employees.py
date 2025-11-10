import os
from typing import Any

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
SPLIT_SYMBOL = "\n"


def read_file(path: str) -> str:
    with open(path, "r") as file:
        file_article = file.read()
    return file_article


def get_employees_info() -> list[str]:
    """Внешнее апи, которое возвращает вам список строк с данными по сотрудникам."""
    return read_file(
        os.path.join(
            BASE_DIR,
            "1_task",
            "input_data.txt",
        )
    ).split(SPLIT_SYMBOL)


def get_parsed_employees_info() -> list[dict[str, int | str]]:
    """Функция парсит данные, полученные из внешнего API и приводит их к стандартизированному виду."""
    data: list[str] = get_employees_info()
    parsed_employees_info: list[Any] = []
    keys: set[str] = {"id", "name", "last_name", "age", "salary", "position"}

    # Ваш код ниже
    line: str
    for line in data:
        words: list[str] = line.split()
        employee: dict[Any, Any] = {}

        i: int
        for i in range(0, len(words), 2):
            key: str = words[i]
            value: str = words[i + 1]

            if key not in keys:
                continue

            if key in {"id", "age"}:
                employee[key] = int(value)

            elif key == "salary":
                from decimal import Decimal

                employee[key] = Decimal(value)

            else:
                employee[key] = value

        parsed_employees_info.append(employee)

    return parsed_employees_info
