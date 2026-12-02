"""Memory-Efficient Revenue Aggregation package initialization.

Exports benchmark data types and profiling routines comparing eager list
comprehensions against lazy generator expressions using ``tracemalloc``.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from revenue_aggregation.aggregation import (
    AggregationBenchmark,
    benchmark_eager_list,
    benchmark_lazy_generator,
    compare_aggregation_strategies,
)

__all__ = [
    "AggregationBenchmark",
    "benchmark_eager_list",
    "benchmark_lazy_generator",
    "compare_aggregation_strategies",
]
