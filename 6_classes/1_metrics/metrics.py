import csv
import os
from datetime import datetime, timezone
from typing import List, Protocol


class Writer(Protocol):
    def write_metrics(self, filepath: str, metrics: List[tuple]): ...


class TxtWriter:
    def write_metrics(self, filepath: str, metrics: List[tuple]):
        with open(filepath, "a", encoding="utf-8") as f:
            for timestamp, name, value in metrics:
                f.write(f"{timestamp} {name} {value}\n")


class CsvWriter:
    def write_metrics(self, filepath: str, metrics: List[tuple]):
        # Determine if the header needs to be written
        write_header = not os.path.exists(filepath) or os.path.getsize(filepath) == 0

        with open(filepath, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            if write_header:
                writer.writerow(["date", "metric", "value"])

            for timestamp, name, value in metrics:
                writer.writerow([timestamp, name, value])


class Statsd:
    def __init__(self, writer: Writer, path: str, buffer_limit: int):
        self._writer = writer
        self._path = path
        self._buffer_limit = buffer_limit
        self._buffer: List[tuple] = []

        # Create the file if it does not exist
        if not os.path.exists(self._path):
            open(self._path, "w").close()

    def _add_metric(self, name: str, value: int):
        now = datetime.now(timezone.utc)
        timestamp_str = now.strftime("%Y-%m-%dT%H:%M:%S%z")
        self._buffer.append((timestamp_str, name, value))

        if len(self._buffer) >= self._buffer_limit:
            self.flush()

    def incr(self, name: str):
        self._add_metric(name, 1)

    def decr(self, name: str):
        self._add_metric(name, -1)

    def flush(self):
        if self._buffer:
            self._writer.write_metrics(self._path, self._buffer)
            self._buffer = []

    # context manager support
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.flush()


def get_txt_statsd(path: str, buffer_limit: int = 10) -> Statsd:
    if not path.endswith(".txt"):
        raise ValueError("File path must end with .txt")
    return Statsd(writer=TxtWriter(), path=path, buffer_limit=buffer_limit)


def get_csv_statsd(path: str, buffer_limit: int = 10) -> Statsd:
    if not path.endswith(".csv"):
        raise ValueError("File path must end with .csv")
    return Statsd(writer=CsvWriter(), path=path, buffer_limit=buffer_limit)
