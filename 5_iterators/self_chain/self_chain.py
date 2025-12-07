from typing import Generator, Iterable, Iterator, TypeVar

T = TypeVar("T")


def chain(*iterables: Iterable[T]) -> Generator[T, None, None]:
    for it in iterables:
        for item in it:
            yield item


class Chain(Iterator[T]):
    def __init__(self, *iterables: Iterable[T]):
        self._iterables = iter(iterables)
        self._current: Iterator[T] | None = None

    def __iter__(self) -> "Chain[T]":
        return self

    def __next__(self) -> T:
        while True:
            if self._current is None:
                try:
                    self._current = iter(next(self._iterables))
                except StopIteration:
                    raise StopIteration

            try:
                return next(self._current)
            except StopIteration:
                self._current = None
