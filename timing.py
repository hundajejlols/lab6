import time
import functools


def log_execution_time(label: str = ""):
    """Decorator that measures and prints execution time in milliseconds.

    Args:
        label: A label printed in the log line. Defaults to the function name
               if an empty string is provided.
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            effective_label = label if label else func.__name__
            start = time.perf_counter()
            result = func(*args, **kwargs)
            end = time.perf_counter()
            duration_ms = (end - start) * 1000
            print(f"[{effective_label}] executed in {duration_ms:.2f} ms")
            return result

        return wrapper

    return decorator
