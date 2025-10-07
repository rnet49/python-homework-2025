def top_10_most_common_words(text: str) -> dict[str, int]:
    """Функция возвращает топ 10 слов, встречающихся в тексте.

    Args:
        text: исходный текст

    Returns:
        словарь типа {слово: количество вхождений}
    """
    most_common = {}
    text = text.lower()
    import re

    text = re.sub(r"[^\w\s]", " ", text)
    words = text.split()
    filtered_words = []
    for word in words:
        if len(word) >= 3:
            filtered_words.append(word)
    words = filtered_words

    words_count = {}
    for word in words:
        if word in words_count:
            words_count[word] += 1
        else:
            words_count[word] = 1

    sorted_words = sorted(words_count.items(), key=lambda item: (-item[1], item[0]))
    most_common = dict(sorted_words[:10])

    return most_common
