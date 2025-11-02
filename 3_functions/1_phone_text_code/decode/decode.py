def decode_numbers(numbers: str) -> str | None:
    """Пишите ваш код здесь."""

    mapping: dict[str, list[str]] = {
        "1": [".", ",", "?", "!", ":", ";"],
        "2": ["а", "б", "в", "г"],
        "3": ["д", "е", "ж", "з"],
        "4": ["и", "й", "к", "л"],
        "5": ["м", "н", "о", "п"],
        "6": ["р", "с", "т", "у"],
        "7": ["ф", "х", "ц", "ч"],
        "8": ["ш", "щ", "ъ", "ы"],
        "9": ["ь", "э", "ю", "я"],
        "0": [" "],
    }

    parts: list[str] = numbers.strip().split()
    result: str = ""

    part: str
    for part in parts:
        key: str = part[0]
        if key not in mapping:
            return None
        if any(ch != part[0] for ch in part):
            return None
        letters: list[str] = mapping[key]
        count: int = len(part)
        if count > len(letters):
            return None
        result += letters[count - 1]
    return result
