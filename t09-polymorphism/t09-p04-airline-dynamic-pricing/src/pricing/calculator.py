"""Problem 9.4: Airline Dynamic Pricing Strategies — Fare Calculator (Medium).

Problem:
    Calculate the final ticket fare by passing a base fare sequentially
    through a pipeline of `PricingStrategy` objects.

Approach:
    1. Validate that the base fare is non-negative.
    2. Start with `current = float(base)` and apply each strategy in order.
    3. Return the final fare rounded to 2 decimal places.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from typing import Any

from pricing.base import PricingStrategy


def price(
    base: float,
    context: dict[str, Any],
    strategies: list[PricingStrategy],
) -> float:
    """Apply a sequence of pricing strategies to a base ticket fare.

    Args:
        base: Starting base fare before adjustments.
        context: Booking metadata dictionary passed to every strategy.
        strategies: Ordered list of `PricingStrategy` instances to apply.

    Returns:
        Final calculated fare rounded to 2 decimal places.

    Raises:
        ValueError: If `base` is negative.
    """
    if base < 0:
        raise ValueError("Base fare cannot be negative.")

    # Pipe the fare through each strategy polymorphically in order.
    current = float(base)
    for strategy in strategies:
        current = strategy.apply(current, context)

    return round(current, 2)
