import os
from typing import Any

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
SPLIT_SYMBOL = ".\n"


def get_article(path: str) -> str:
    with open(path, "r") as file:
        file_article = file.read()
    return file_article


def get_correct_article() -> str:
    return get_article(os.path.join(BASE_DIR, "4_safe_text", "articles", "correct_article.txt"))


def get_wrong_article() -> str:
    return get_article(os.path.join(BASE_DIR, "4_safe_text", "articles", "wrong_article.txt"))


def recover_article() -> str:
    wrong_article: str = get_wrong_article()

    # Ваш код ниже, возвращайте уже отредактированный текст!
    sentences: list[str] = wrong_article.split(".\n")
    print(sentences)

    restored_sentences: list[Any] = []

    sentence: str
    for sentence in sentences:
        if not sentence:
            continue

        excl_count: int = 0
        i: int = len(sentence) - 1
        while i >= 0 and sentence[i] == "!":
            excl_count += 1
            i -= 1

        core_sentence: str = sentence[: len(sentence) - excl_count]

        reversed_sentence: str = core_sentence[::-1]

        restored: str = reversed_sentence.lower().replace("woof-woof", "cat")

        restored = restored[0].upper() + restored[1:]

        restored_sentences.append(restored)

    restored_article: str = ".\n".join(restored_sentences) + ".\n"

    return restored_article
