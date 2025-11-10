from typing import Any


def encode_text(text: str) -> str | None:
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
    reverse: dict[Any, Any] = {}
    digit: str
    letters: list[str]
    for digit, letters in mapping.items():
        i: int
        ch: str
        for i, ch in enumerate(letters, start=1):
            reverse[ch] = digit * i

    text = text.lower()
    result_parts = []

    for ch in text:
        if ch not in reverse:
            return None
        result_parts.append(reverse[ch])

    return " ".join(result_parts)
