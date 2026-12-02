"""Resilient Exchange-Rate Client package.

Exposes closure-based `retry` and `ttl_cache` decorators along with a
deterministic `SimulatedClock` helper for wait-free testing of resilient API
clients.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from exchange_client.client import SimulatedClock, retry, ttl_cache

__all__ = ["SimulatedClock", "retry", "ttl_cache"]
