"""Memory-Efficient Revenue Aggregation.

Benchmarks summing high-value order amounts (``i % 2000 > 1000``) across one
million synthetic orders by comparing an eager list comprehension against a
lazy generator expression while measuring peak heap usage via ``tracemalloc``.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

import gc
import tracemalloc
from typing import TypedDict

BYTES_PER_MEGABYTE = 1024 * 1024


class AggregationBenchmark(TypedDict):
    """Memory and result summary for a single revenue aggregation run."""

    strategy: str
    total_revenue: int
    peak_bytes: int
    peak_megabytes: float


def _validate_parameters(order_count: int, threshold: int, modulus: int) -> None:
    """Validate order generation parameters before running a benchmark."""
    if order_count < 0:
        raise ValueError(f"order_count must be non-negative, got {order_count}.")
    if modulus <= 0:
        raise ValueError(f"modulus must be positive, got {modulus}.")
    if threshold < 0:
        raise ValueError(f"threshold must be non-negative, got {threshold}.")


def benchmark_eager_list(
    order_count: int,
    threshold: int = 1000,
    modulus: int = 2000,
) -> AggregationBenchmark:
    """Aggregate qualifying order revenue using an eager list comprehension.

    Args:
        order_count: Number of synthetic orders to generate.
        threshold: Exclusive lower bound for qualifying order amounts.
        modulus: Upper cycle modulus applied as ``index % modulus``.

    Returns:
        An ``AggregationBenchmark`` recording total revenue and peak memory.
    """
    _validate_parameters(order_count, threshold, modulus)
    # Reclaim unreferenced objects so peak memory reflects only this allocation
    gc.collect()
    tracemalloc.start()
    try:
        # Materialize all qualifying order amounts in memory at once
        qualifying_amounts = [
            amount
            for idx in range(order_count)
            if (amount := idx % modulus) > threshold
        ]
        total_revenue = sum(qualifying_amounts)
        _, peak_bytes = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    return {
        "strategy": "list_comprehension",
        "total_revenue": total_revenue,
        "peak_bytes": peak_bytes,
        "peak_megabytes": round(peak_bytes / BYTES_PER_MEGABYTE, 4),
    }


def benchmark_lazy_generator(
    order_count: int,
    threshold: int = 1000,
    modulus: int = 2000,
) -> AggregationBenchmark:
    """Aggregate qualifying order revenue using a lazy generator expression.

    Args:
        order_count: Number of synthetic orders to generate.
        threshold: Exclusive lower bound for qualifying order amounts.
        modulus: Upper cycle modulus applied as ``index % modulus``.

    Returns:
        An ``AggregationBenchmark`` recording total revenue and peak memory.
    """
    _validate_parameters(order_count, threshold, modulus)
    # Reclaim prior allocations before profiling the streaming generator
    gc.collect()
    tracemalloc.start()
    try:
        # Stream qualifying amounts one at a time directly into sum()
        total_revenue = sum(
            amount
            for idx in range(order_count)
            if (amount := idx % modulus) > threshold
        )
        _, peak_bytes = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    return {
        "strategy": "generator_expression",
        "total_revenue": total_revenue,
        "peak_bytes": peak_bytes,
        "peak_megabytes": round(peak_bytes / BYTES_PER_MEGABYTE, 4),
    }


def compare_aggregation_strategies(
    order_count: int = 1_000_000,
    threshold: int = 1000,
    modulus: int = 2000,
) -> tuple[AggregationBenchmark, AggregationBenchmark]:
    """Run both eager and lazy benchmarks and verify identical totals."""
    eager_result = benchmark_eager_list(order_count, threshold, modulus)
    lazy_result = benchmark_lazy_generator(order_count, threshold, modulus)
    if eager_result["total_revenue"] != lazy_result["total_revenue"]:
        raise RuntimeError("Revenue totals diverged between eager and lazy strategies.")
    return eager_result, lazy_result


def run_demo() -> None:
    """Profile eager vs. lazy revenue aggregation over 1,000,000 orders."""
    order_count = 1_000_000
    eager_metrics, lazy_metrics = compare_aggregation_strategies(order_count)
    memory_saved_mb = round(
        (eager_metrics["peak_bytes"] - lazy_metrics["peak_bytes"]) / BYTES_PER_MEGABYTE,
        4,
    )

    print(f"Orders processed                  : {order_count:,}")
    print(f"Total revenue (amount > 1000)     : {lazy_metrics['total_revenue']:,}")
    print(f"List comprehension peak memory    : {eager_metrics['peak_megabytes']:.4f} MB")
    print(f"Generator expression peak memory  : {lazy_metrics['peak_megabytes']:.4f} MB")
    print(f"Peak memory saved by generator    : {memory_saved_mb:.4f} MB")


if __name__ == "__main__":
    run_demo()
