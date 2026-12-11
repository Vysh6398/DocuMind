"""Small reusable tools: a retry decorator and a timer context manager."""

import functools
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def retry(
    times: int = 3,
    backoff: float = 0.5,
    exceptions: tuple[type[Exception], ...] = (Exception,),
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Re-run a function when it raises, waiting longer after each failure."""

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(1, times):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    time.sleep(backoff * 2 ** (attempt - 1))
            return func(*args, **kwargs)  # last try: let any error escape

        return wrapper

    return decorator


@contextmanager
def timer(label: str) -> Iterator[dict[str, float]]:
    """Measure how long the code inside `with timer(...)` takes."""
    result = {"seconds": 0.0}
    start = time.perf_counter()
    try:
        yield result
    finally:
        result["seconds"] = time.perf_counter() - start
        print(f"{label}: {result['seconds']:.3f}s")
