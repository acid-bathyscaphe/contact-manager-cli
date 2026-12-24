import functools
import logging
import time

logger = logging.getLogger("contactmanagercli")


def log_calls(func):
    """Записывает в DEBUG начало и завершение вызова функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Вызов %s", func.__qualname__)
        result = func(*args, **kwargs)
        logger.debug("Завершён вызов %s", func.__qualname__)
        return result

    return wrapper


def count_calls(func):
    """Подсчитывает количество вызовов функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def measure_time(func):
    """Измеряет время выполнения функции и записывает его в DEBUG-лог."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            logger.debug(
                "Функция %s выполнена за %.6f секунд",
                func.__qualname__,
                elapsed,
            )

    return wrapper
