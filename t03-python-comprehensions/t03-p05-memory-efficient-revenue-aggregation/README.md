# T03-P05: Memory-Efficient Revenue Aggregation

**Difficulty:** Hard

## Problem Overview

Batch finance pipelines frequently fail with out-of-memory errors when materializing large filtered datasets in lists solely to pass them to an aggregator such as `sum()`. This module benchmarks summing high-value orders (`amount = idx % 2000`, keeping `amount > 1000`) across 1,000,000 records using both a list comprehension and a generator expression.

## Approach

1. Run garbage collection before each profiling window so `tracemalloc` isolates memory allocated by the target strategy.
2. Execute `benchmark_eager_list()` to materialize all qualifying amounts in a list before calling `sum()`.
3. Execute `benchmark_lazy_generator()` to stream qualifying amounts one element at a time directly into `sum()` without allocating an intermediate container.
4. Verify that both strategies compute the exact same revenue total (`749,250,000`) and report peak memory savings in megabytes.

## Sample Input

```python
order_count = 1_000_000
```

## Sample Output

```text
Orders processed                  : 1,000,000
Total revenue (amount > 1000)     : 749,250,000
List comprehension peak memory    : ~18.0 MB (varies by Python version and platform)
Generator expression peak memory  : <0.01 MB
Peak memory saved by generator    : ~18.0 MB
```

## Running the Module

```powershell
$env:PYTHONPATH = "src"
python -m revenue_aggregation.aggregation
```

Or run directly:

```powershell
python src/revenue_aggregation/aggregation.py
```
