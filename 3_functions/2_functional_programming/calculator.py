"""Реализуйте необходимые функции ниже."""


def zero(op=None):
    """Функция для числа 0."""
    return 0 if op is None else op(0)


def one(op=None):
    """Функция для числа 1."""
    return 1 if op is None else op(1)


def two(op=None):
    """Функция для числа 2."""
    return 2 if op is None else op(2)


def three(op=None):
    """Функция для числа 3."""
    return 3 if op is None else op(3)


def four(op=None):
    """Функция для числа 4."""
    return 4 if op is None else op(4)


def five(op=None):
    """Функция для числа 5."""
    return 5 if op is None else op(5)


def six(op=None):
    """Функция для числа 6."""
    return 6 if op is None else op(6)


def seven(op=None):
    """Функция для числа 7."""
    return 7 if op is None else op(7)


def eight(op=None):
    """Функция для числа 8."""
    return 8 if op is None else op(8)


def nine(op=None):
    """Функция для числа 9."""
    return 9 if op is None else op(9)


def plus(y):
    """Функция для операции сложения."""
    return lambda x: x + y


def minus(y):
    """Функция для операции вычитания."""
    return lambda x: x - y


def times(y):
    """Функция для операции умножения."""
    return lambda x: x * y


def divided_by(y):
    """Функция для операции деления."""
    return lambda x: x // y if y != 0 else None
