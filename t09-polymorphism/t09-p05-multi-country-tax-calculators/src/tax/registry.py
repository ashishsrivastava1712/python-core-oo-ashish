"""Problem 9.5: Multi-Country Tax Calculators — Policy Registry (Hard).

Problem:
    Allow new countries or states to plug in their own `TaxPolicy` without
    editing any central `if/elif` chain (Open/Closed Principle).

Approach:
    1. Keep a module-level `_REGISTRY` dictionary mapping uppercase region
       codes (e.g., `'IN'`, `'AE'`, `'US-CA'`) to `TaxPolicy` instances.
    2. Provide a `@register(region)` class decorator that instantiates and
       stores each decorated `TaxPolicy` subclass automatically.
    3. Provide `get_policy(region)` for clean lookups.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from collections.abc import Callable

from tax.base import TaxPolicy

# Central mapping of normalized region code -> TaxPolicy instance.
_REGISTRY: dict[str, TaxPolicy] = {}


def register(region: str) -> Callable[[type[TaxPolicy]], type[TaxPolicy]]:
    """Class decorator that registers a `TaxPolicy` subclass for `region`.

    Args:
        region: Region or country code (e.g., `'IN'`, `'AE'`, `'US-CA'`).

    Returns:
        A decorator function that registers and returns the decorated class.

    Raises:
        ValueError: If `region` is empty.
    """
    key = region.strip().upper()
    if not key:
        raise ValueError("Region code cannot be empty.")

    def decorator(policy_cls: type[TaxPolicy]) -> type[TaxPolicy]:
        # Instantiate the policy once and store it under the normalized code.
        _REGISTRY[key] = policy_cls()
        return policy_cls

    return decorator


def get_policy(region: str) -> TaxPolicy | None:
    """Look up the registered `TaxPolicy` for `region`, or return `None`.

    Args:
        region: Region code to look up (case-insensitive).

    Returns:
        Registered `TaxPolicy` instance if found, otherwise `None`.
    """
    return _REGISTRY.get(region.strip().upper())
