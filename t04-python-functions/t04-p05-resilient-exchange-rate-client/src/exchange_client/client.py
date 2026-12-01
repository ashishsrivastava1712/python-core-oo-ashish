"""Resilient Exchange-Rate Client (Topic 4.5 - Hard).

Problem:
    Wrap an unreliable external exchange-rate API call with two reusable
    closure-based decorators that preserve function metadata via
    ``functools.wraps``:
      1. ``@retry(times=3, sleep=time.sleep)``: retries transient exceptions
         up to ``times`` attempts using an injectable ``sleep`` function.
      2. ``@ttl_cache(seconds=60, clock=time.monotonic)``: caches successful
         responses for ``seconds`` using an injectable ``clock`` function
         (failed calls that raise exceptions are never cached).

Approach:
    1. Implement ``retry`` as a decorator factory storing ``times`` and
       ``sleep`` in a closure; loop through attempts 1..``times`` and sleep
       between retries before re-raising on the final failure.
    2. Implement ``ttl_cache`` as a decorator factory keeping a closure dict
       ``cache[key] = (expiry_time, value)``; return cached values while
       ``clock() < expiry_time``.
    3. Stack ``@ttl_cache`` on the outside of ``@retry`` so cache hits skip
       both retries and network calls, while cache misses retry transient
       failures and cache the recovered result.
    4. Demonstrate with a deterministic fake clock and no-op sleep so the
       demo runs instantly with zero real waiting.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

import time
from collections.abc import Callable
from functools import wraps
from typing import Any


def retry(
    times: int = 3,
    sleep: Callable[[float], None] = time.sleep,
    delay: float = 0.0,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator factory that retries a failing function up to ``times`` tries.

    Args:
        times: Maximum number of attempts (must be >= 1, default 3).
        sleep: Injectable sleep function called between retries
            (default ``time.sleep``).
        delay: Seconds to pause between failed attempts (default ``0.0``).

    Returns:
        A decorator that wraps a callable with retry behavior.

    Raises:
        ValueError: If ``times < 1``.
    """
    if times < 1:
        raise ValueError(f"times must be at least 1, got {times}.")

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        # @wraps preserves the wrapped function's __name__ and __doc__.
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    # On the last attempt, let the exception propagate to caller.
                    if attempt == times:
                        raise
                    print(f"attempt {attempt} failed")
                    sleep(delay)
            return None  # Unreachable; satisfies static type checkers.

        return wrapper

    return decorator


def ttl_cache(
    seconds: float = 60,
    clock: Callable[[], float] = time.monotonic,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator factory that caches successful results for ``seconds``.

    Args:
        seconds: Time-to-live for cached entries in seconds (must be > 0).
        clock: Injectable clock returning current time in seconds
            (default ``time.monotonic``).

    Returns:
        A decorator that memoizes return values until their TTL expires.

    Raises:
        ValueError: If ``seconds <= 0``.
    """
    if seconds <= 0:
        raise ValueError(f"seconds must be positive, got {seconds}.")

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        # Closure dict maps (args, sorted_kwargs) -> (expiry_timestamp, result).
        cache: dict[tuple[Any, ...], tuple[float, Any]] = {}

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            key = (args, tuple(sorted(kwargs.items())))
            now = clock()

            # Serve from cache if key exists and has not expired yet.
            if key in cache:
                expiry, cached_value = cache[key]
                if now < expiry:
                    print("cache hit")
                    return cached_value

            # Cache miss or expired: call the underlying function.
            # If func raises, we exit here so failures are never cached.
            result = func(*args, **kwargs)
            cache[key] = (clock() + seconds, result)
            return result

        return wrapper

    return decorator


def _run_demo() -> None:
    """Demonstrate stacked ``@ttl_cache`` and ``@retry`` with zero real waiting."""
    # Use a deterministic fake clock and instant sleep for a wait-free demo.
    current_time = [0.0]
    underlying_calls = 0

    def fake_clock() -> float:
        return current_time[0]

    def fake_sleep(secs: float) -> None:
        current_time[0] += secs

    # Outer @ttl_cache checks cache first; inner @retry handles transient errors.
    @ttl_cache(seconds=60, clock=fake_clock)
    @retry(times=3, sleep=fake_sleep)
    def fetch_rate(currency: str) -> float:
        """Simulated flaky exchange-rate API that fails twice before succeeding."""
        nonlocal underlying_calls
        underlying_calls += 1
        if underlying_calls < 3:
            raise ConnectionError(f"Temporary API failure for {currency}")
        return 83.2

    # First call: fails twice, succeeds on 3rd attempt, and caches 83.2.
    print(fetch_rate("USD"))

    # Second call 10 seconds later (within 60s TTL): served directly from cache.
    current_time[0] += 10.0
    print(fetch_rate("USD"))

    print(f"underlying calls = {underlying_calls}")


if __name__ == "__main__":
    _run_demo()
