"""Composable Discount Rules Engine.

Implements reusable pricing rule factories using closures and first-class
functions so promotional campaigns can be assembled as ordered pipelines
without hardcoding campaign-specific conditional branches.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import TypeAlias

# A discount rule transforms an incoming monetary price into a new price.
DiscountRule: TypeAlias = Callable[[float], float]


def percent_off(pct: float) -> DiscountRule:
    """Create a rule that reduces a price by ``pct`` percent.

    Args:
        pct: Percentage discount between ``0.0`` and ``100.0`` inclusive.

    Returns:
        A closure accepting a price and returning the discounted price.

    Raises:
        ValueError: If ``pct`` falls outside ``[0.0, 100.0]``.
    """
    if not 0.0 <= pct <= 100.0:
        raise ValueError(f"Discount percentage must be within [0, 100], got {pct}.")

    # Capture the retention factor in the closure to avoid recomputing per call.
    retention_factor = 1.0 - (pct / 100.0)

    def _apply_percentage(current_price: float) -> float:
        return current_price * retention_factor

    return _apply_percentage


def flat_off(amount: float) -> DiscountRule:
    """Create a rule that subtracts a fixed currency amount from a price.

    Args:
        amount: Non-negative fixed deduction.

    Returns:
        A closure deducting ``amount`` while clamping the result at ``0.0``.

    Raises:
        ValueError: If ``amount`` is negative.
    """
    if amount < 0.0:
        raise ValueError(f"Flat discount amount must be non-negative, got {amount}.")

    def _apply_flat_deduction(current_price: float) -> float:
        return max(0.0, current_price - amount)

    return _apply_flat_deduction


def min_price(floor: float) -> DiscountRule:
    """Create a rule enforcing a minimum selling price floor.

    Args:
        floor: Non-negative minimum allowable price.

    Returns:
        A closure returning ``max(floor, current_price)``.

    Raises:
        ValueError: If ``floor`` is negative.
    """
    if floor < 0.0:
        raise ValueError(f"Price floor must be non-negative, got {floor}.")

    def _enforce_floor(current_price: float) -> float:
        return max(floor, current_price)

    return _enforce_floor


def apply_discounts(price: float, rules: Iterable[DiscountRule]) -> float:
    """Apply an ordered sequence of discount rules to an initial price.

    Args:
        price: Non-negative starting price.
        rules: Iterable of ``DiscountRule`` callables evaluated left-to-right.

    Returns:
        Final price rounded to 2 decimal places.

    Raises:
        ValueError: If ``price`` is negative.
    """
    if price < 0.0:
        raise ValueError(f"Initial price must be non-negative, got {price}.")

    # Thread the evolving price through each composed rule in pipeline order.
    running_total = float(price)
    for rule in rules:
        running_total = rule(running_total)

    return round(running_total, 2)


def main() -> None:
    """Demonstrate composing and running promotional discount pipelines."""
    festive_pipeline: list[DiscountRule] = [
        percent_off(10.0),
        flat_off(100.0),
        min_price(500.0),
    ]

    clearance_pipeline: list[DiscountRule] = [
        percent_off(25.0),
        flat_off(150.0),
        min_price(300.0),
    ]

    sample_cases: list[tuple[str, float, list[DiscountRule]]] = [
        ("Festive campaign on 2000.0", 2000.0, festive_pipeline),
        ("Festive campaign on 550.0 (floor triggered)", 550.0, festive_pipeline),
        ("Clearance campaign on 1200.0", 1200.0, clearance_pipeline),
        ("Clearance campaign on 480.0 (floor triggered)", 480.0, clearance_pipeline),
    ]

    for description, base_price, pipeline in sample_cases:
        final_price = apply_discounts(base_price, pipeline)
        print(f"{description} -> {final_price:.2f}")


if __name__ == "__main__":
    main()
