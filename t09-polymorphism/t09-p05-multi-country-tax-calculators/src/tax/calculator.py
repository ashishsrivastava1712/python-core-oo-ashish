"""Problem 9.5: Multi-Country Tax Calculators — Tax Dispatch (Hard).

Problem:
    Provide a single `tax_for(region, amount)` entry point that finds the
    registered tax policy for `region`, computes the tax, and raises
    `UnknownRegionError` if the region is not registered.

Approach:
    1. Import `tax.policies` so built-in regional policies register on import.
    2. Look up the policy via `get_policy(region)`.
    3. Raise `UnknownRegionError` if missing; otherwise call `policy.compute(amount)`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

# Import built-in policies so their @register decorators execute immediately.
import tax.policies as _policies  # noqa: F401
from tax.base import Money, UnknownRegionError
from tax.registry import get_policy


def tax_for(region: str, amount: Money) -> Money:
    """Compute regional tax for `amount` using the registered policy.

    Args:
        region: Region code such as `'IN'`, `'AE'`, or `'US-CA'`.
        amount: Taxable subtotal as a `Money` value.

    Returns:
        Computed tax as a `Money` value.

    Raises:
        UnknownRegionError: If no tax policy is registered for `region`.
    """
    policy = get_policy(region)
    if policy is None:
        raise UnknownRegionError(f"Unknown tax region: '{region}'")

    # Polymorphic dispatch — calculator knows nothing about specific countries.
    return policy.compute(amount)
