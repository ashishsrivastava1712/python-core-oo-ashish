"""Memory-Efficient Revenue Aggregation (Topic 3.5 - Hard).

Problem:
    Aggregate high-value transactions across ``n = 1_000_000`` synthetic
    records where ``amount = i % 2000`` and we sum every ``amount > 1000``.
    Compare two approaches using ``tracemalloc``:
      (a) A list comprehension that materializes all matching amounts in RAM.
      (b) A generator expression that streams one value at a time in O(1) space.

Approach:
    1. Implement ``sum_with_list_comp(n)`` using ``sum([...])``.
    2. Implement ``sum_with_generator(n)`` using ``sum(...)``.
    3. Measure peak memory allocation for each function with ``tracemalloc``.
    4. Verify both methods return the exact same revenue total (``749250000``)
       while the generator expression uses orders of magnitude less memory.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

import tracemalloc
from collections.abc import Callable


def sum_with_list_comp(n: int = 1_000_000) -> int:
    """Sum qualifying amounts (> 1000) by building an intermediate list.

    Args:
        n: Number of synthetic transaction records (default 1,000,000).

    Returns:
        Total revenue from transactions with ``amount > 1000``.
    """
    # Builds a full list of ~500,000 integers in memory before summing them.
    return sum([i % 2000 for i in range(n) if i % 2000 > 1000])


def sum_with_generator(n: int = 1_000_000) -> int:
    """Sum qualifying amounts (> 1000) lazily using a generator expression.

    Args:
        n: Number of synthetic transaction records (default 1,000,000).

    Returns:
        Total revenue from transactions with ``amount > 1000``.
    """
    # Streams one qualifying integer at a time directly into sum() -> O(1) memory.
    return sum(i % 2000 for i in range(n) if i % 2000 > 1000)


def measure_peak_memory(
    func: Callable[[int], int],
    n: int = 1_000_000,
) -> tuple[int, int]:
    """Run an aggregation function and record its result and peak memory.

    Args:
        func: Aggregation function accepting ``n`` and returning the total.
        n: Number of records to process.

    Returns:
        A tuple ``(total, peak_bytes)`` where ``peak_bytes`` is the peak
        traced memory reported by ``tracemalloc``.
    """
    # Start a clean memory trace, execute the function, then stop tracing.
    tracemalloc.start()
    try:
        total = func(n)
        _, peak_bytes = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return total, peak_bytes


if __name__ == "__main__":
    n_records = 1_000_000
    list_total, list_peak = measure_peak_memory(sum_with_list_comp, n_records)
    gen_total, gen_peak = measure_peak_memory(sum_with_generator, n_records)

    print(f"List comprehension : total = {list_total}, peak memory = {list_peak:,} bytes")
    print(f"Generator expr     : total = {gen_total}, peak memory = {gen_peak:,} bytes")
