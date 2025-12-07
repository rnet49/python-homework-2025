from typing import Generator, Iterable, Iterator, TypeVar

T = TypeVar("T")


def cycle(iterable: Iterable[T]) -> Generator[T, None, None]:
    saved: list[T] = []

    for item in iterable:
        yield item
        saved.append(item)

    if not saved:
        return

    while True:
        for item in saved:
            yield item


class Cycle(Iterator[T]):
    def __init__(self, iterable: Iterable[T]):
        self._saved: list[T] = list(iterable)
        self._index: int = 0

    def __iter__(self) -> "Cycle[T]":
        return self

    def __next__(self) -> T:
        if not self._saved:
            raise StopIteration

        item = self._saved[self._index]
        self._index = (self._index + 1) % len(self._saved)
        return item
