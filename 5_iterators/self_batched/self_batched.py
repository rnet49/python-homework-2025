from typing import Generator, Iterable, Iterator, Tuple, TypeVar

T = TypeVar("T")


def batched(iterable: Iterable[T], n: int) -> Generator[Tuple[T, ...], None, None]:
    if n <= 0:
        raise ValueError("n must be > 0")

    batch: list[T] = []
    for item in iterable:
        batch.append(item)
        if len(batch) == n:
            yield tuple(batch)
            batch = []

    if batch:
        yield tuple(batch)


class Batched(Iterator[Tuple[T, ...]]):
    def __init__(self, iterable: Iterable[T], n: int):
        if n <= 0:
            raise ValueError("n must be > 0")
        self._iter = iter(iterable)
        self._n = n

    def __iter__(self) -> "Batched[T]":
        return self

    def __next__(self) -> Tuple[T, ...]:
        batch: list[T] = []

        for _ in range(self._n):
            try:
                batch.append(next(self._iter))
            except StopIteration:
                if not batch:
                    raise
                break

        return tuple(batch)
