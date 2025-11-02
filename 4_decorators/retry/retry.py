def retry(count: int, delay, handled_exceptions: tuple = (Exception,)):
    """Декоратор для повторных попыток выполнения функции."""
    if count < 1:
        raise ValueError("count must be at least 1")

    import time

    def decorator(func):
        def wrapper(*args, **kwargs):
            attempts: int = count
            while attempts > 0:
                try:
                    return func(*args, **kwargs)
                except handled_exceptions:
                    attempts -= 1
                    if attempts == 0:
                        raise
                    time.sleep(delay.total_seconds())

        return wrapper

    return decorator
