import logging
import time

from typing import Callable, TypeVar


T = TypeVar("T")

logger = logging.getLogger(__name__)


class TransientError(Exception):
    """An error that may disappear when the operation is retried."""


class PermanentError(Exception):
    """An error that is unlikely to be fixed by retrying."""


def call_with_retry(
    fn: Callable[[], T],
    attempts: int = 4,
    base_delay: float = 0.5,
    sleep: Callable[[float], None] = time.sleep,
) -> T:
    """
    Execute a function with retries and exponential backoff.

    Only TransientError is retried.
    Other exceptions are raised immediately.
    """

    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    if base_delay < 0:
        raise ValueError("base_delay cannot be negative")

    for attempt in range(1, attempts + 1):

        try:
            return fn()

        except TransientError as error:

            if attempt == attempts:
                raise

            delay = base_delay * (2 ** (attempt - 1))

            logger.warning(
                "Attempt %d failed: %s; retrying in %.1fs",
                attempt,
                error,
                delay,
            )

            sleep(delay)

    raise RuntimeError("Unexpected retry loop termination")