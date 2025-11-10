def format_phone(phone_number: str) -> str:
    """Функция возвращает отформатированный телефон.

    Args:
        phone_number: исходный телефон

    Returns:
        отформатированный телефон
    """
    import re

    phone_number = re.sub(r"\D", "", phone_number)

    if len(phone_number) == 11 and phone_number[0] in ("7", "8") and phone_number[1] == "9":
        formatted_number = "8" + phone_number[1:]
    elif len(phone_number) == 10 and phone_number[0] == "9":
        formatted_number = "8" + phone_number
    else:
        return phone_number
    part1 = f"{formatted_number[0]} ({formatted_number[1:4]})"
    part2 = f"{formatted_number[4:7]}-{formatted_number[7:9]}-{formatted_number[9:11]}"
    correct_number = f"{part1} {part2}"

    return correct_number
