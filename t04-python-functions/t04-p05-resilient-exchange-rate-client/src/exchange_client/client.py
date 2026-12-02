"""Resilient Exchange-Rate Client with Retry and TTL Cache Decorators.

Implements two composable function decorators using closures and
``functools.wraps``:
1. ``@retry`` retries transient failures up to a bounded attempt count using an
   injectable sleep callable.
2. ``@ttl_cache`` memoizes successful results for a time-to-live window using an
   injectable monotonic clock callable.

Includes a deterministic ``SimulatedClock`` and a runnable demonstration
tracking actual underlying API invocations without real wall-clock waiting.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from collections.abc import Callable
from functools import wraps
import time
from typing import Any, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

ClockFn = Callable[[], float]
SleepFn = Callable[[float], None]
FailureHook = Callable[[int, BaseException], None]
CacheHitHook = Callable[[tuple[Any, ...]], None]


class SimulatedClock:
    """Deterministic clock and sleep provider for wait-free decorator testing."""

    def __init__(self, initial_seconds: float = 0.0) -> None:
        self._elapsed: float = initial_seconds
        self.sleep_log: list[float] = []

    def now(self) -> float:
        """Return the current synthetic timestamp in seconds."""
        return self._elapsed

    def advance(self, seconds: float) -> None:
        """Move synthetic time forward without blocking."""
        if seconds < 0.0:
            raise ValueError(f"Cannot advance clock by negative seconds: {seconds}.")
        self._elapsed += seconds

    def sleep(self, seconds: float) -> None:
        """Record a sleep call and advance synthetic time by ``seconds``."""
        if seconds < 0.0:
            raise ValueError(f"Sleep duration must be non-negative, got {seconds}.")
        self.sleep_log.append(seconds)
        self._elapsed += seconds


def retry(
    times: int = 3,
    *,
    delay: float = 0.0,
    sleep_fn: SleepFn = time.sleep,
    exceptions: tuple[type[BaseException], ...] = (Exception,),
    on_failure: FailureHook | None = None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Retry a callable up to ``times`` attempts when matching exceptions occur.

    Args:
        times: Total number of attempts (must be at least 1).
        delay: Backoff duration in seconds passed to ``sleep_fn`` between retries.
        sleep_fn: Injectable wait function; defaults to ``time.sleep``.
        exceptions: Tuple of exception types that trigger a retry.
        on_failure: Optional callback invoked as ``on_failure(attempt, exc)`` on
            each failed attempt.

    Returns:
        A decorator wrapping the target callable with bounded retry behavior.
    """
    if times < 1:
        raise ValueError(f"'times' must be at least 1, got {times}.")
    if delay < 0.0:
        raise ValueError(f"'delay' must be non-negative, got {delay}.")

    def _decorator(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def _wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            last_error: BaseException | None = None
            # Attempt the wrapped function up to `times` before propagating failure.
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    last_error = exc
                    if on_failure is not None:
                        on_failure(attempt, exc)
                    # Sleep only between failed attempts, not after the final try.
                    if attempt < times and delay > 0.0:
                        sleep_fn(delay)

            assert last_error is not None
            raise last_error

        return _wrapper

    return _decorator


def _make_cache_key(
    args: tuple[Any, ...], kwargs: dict[str, Any]
) -> tuple[Any, ...]:
    """Construct a deterministic hashable key from positional and keyword args."""
    if not kwargs:
        return args
    sorted_items = tuple(sorted(kwargs.items()))
    return (args, sorted_items)


def ttl_cache(
    seconds: float = 60.0,
    *,
    clock_fn: ClockFn = time.monotonic,
    on_hit: CacheHitHook | None = None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Cache successful callable results for ``seconds`` using an injectable clock.

    Args:
        seconds: Positive cache lifetime in seconds.
        clock_fn: Injectable monotonic clock callable returning seconds.
        on_hit: Optional callback invoked with the cache key on a cache hit.

    Returns:
        A decorator storing successful return values until their TTL expires.
    """
    if seconds <= 0.0:
        raise ValueError(f"TTL 'seconds' must be positive, got {seconds}.")

    def _decorator(func: Callable[P, R]) -> Callable[P, R]:
        # Closure-local store mapping argument keys to (expiry_timestamp, result).
        entries: dict[tuple[Any, ...], tuple[float, R]] = {}

        @wraps(func)
        def _wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            cache_key = _make_cache_key(args, kwargs)
            now = clock_fn()

            # Serve from cache only while the stored entry has not expired.
            cached = entries.get(cache_key)
            if cached is not None:
                expires_at, stored_value = cached
                if now < expires_at:
                    if on_hit is not None:
                        on_hit(cache_key)
                    return stored_value
                # Evict stale entry before recomputing.
                del entries[cache_key]

            # Exceptions propagate directly and are never stored in the cache.
            fresh_value = func(*args, **kwargs)
            entries[cache_key] = (clock_fn() + seconds, fresh_value)
            return fresh_value

        return _wrapper

    return _decorator


def main() -> None:
    """Demonstrate stacked retry and TTL cache decorators with a synthetic clock."""
    clock = SimulatedClock()
    underlying_calls = 0
    transient_failures_left = 2

    def _log_failure(attempt: int, exc: BaseException) -> None:
        print(f"attempt {attempt} failed ({exc})")

    def _log_cache_hit(key: tuple[Any, ...]) -> None:
        print(f"cache hit for {key}")

    @ttl_cache(seconds=60.0, clock_fn=clock.now, on_hit=_log_cache_hit)
    @retry(
        times=3,
        delay=0.5,
        sleep_fn=clock.sleep,
        exceptions=(RuntimeError,),
        on_failure=_log_failure,
    )
    def get_rate(currency: str) -> float:
        """Simulated flaky upstream FX rate endpoint."""
        nonlocal underlying_calls, transient_failures_left
        underlying_calls += 1
        if transient_failures_left > 0:
            transient_failures_left -= 1
            raise RuntimeError(f"upstream timeout fetching {currency}")
        rates = {"USD": 83.2, "EUR": 90.4}
        return rates[currency]

    # First call fails twice and succeeds on attempt 3.
    first_quote = get_rate("USD")
    print(f"quote 1 (t={clock.now():.1f}s): {first_quote}")

    # Advance 10 seconds (within 60s TTL) -> served directly from cache.
    clock.advance(10.0)
    second_quote = get_rate("USD")
    print(f"quote 2 (t={clock.now():.1f}s): {second_quote}")
    print(f"underlying calls so far = {underlying_calls}")

    # Advance another 55 seconds (past 60s TTL) -> cache expires, upstream called again.
    clock.advance(55.0)
    third_quote = get_rate("USD")
    print(f"quote 3 (t={clock.now():.1f}s): {third_quote}")
    print(f"total underlying calls = {underlying_calls}")


if __name__ == "__main__":
    main()
