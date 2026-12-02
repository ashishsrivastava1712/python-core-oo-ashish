# 4.5 - Resilient Exchange-Rate Client with Retry and Cache Decorators

**Difficulty:** Hard

## Industry Scenario
A fintech service queries an unreliable paid exchange-rate API. To protect latency and control API spend, the client must retry transient network failures and cache successful responses for 60 seconds.

## Problem Statement
Implement two closure-based decorators preserving function metadata with `functools.wraps`:
- `@retry(times=3, *, delay=0.0, sleep_fn=time.sleep, exceptions=(Exception,), on_failure=None)` - retries matching exceptions up to `times` total attempts using an injectable sleep function.
- `@ttl_cache(seconds=60.0, *, clock_fn=time.monotonic, on_hit=None)` - caches successful return values for `seconds` using an injectable clock function without caching raised exceptions.

Provide a wait-free demonstration counting actual underlying calls to the wrapped function.

## Design Approach
- `ParamSpec` and `TypeVar` preserve exact call signatures for static type checking under strict `mypy`.
- `ttl_cache` wraps `retry` on the outside so a cache hit bypasses both retries and upstream network calls, while a cache miss allows `retry` to recover from transient errors before caching the fresh answer.
- `SimulatedClock` implements `now()`, `advance()`, and `sleep()`, allowing deterministic verification of retry backoffs and TTL expiration with zero wall-clock waiting.

## Usage

Run the demonstration script:

```powershell
uv run --active python src/exchange_client/client.py
```

Or import the decorators directly:

```python
from exchange_client import SimulatedClock, retry, ttl_cache
```

## Sample Output

```text
attempt 1 failed (upstream timeout fetching USD)
attempt 2 failed (upstream timeout fetching USD)
quote 1 (t=1.0s): 83.2
cache hit for ('USD',)
quote 2 (t=11.0s): 83.2
underlying calls so far = 3
quote 3 (t=66.0s): 83.2
total underlying calls = 4
```
