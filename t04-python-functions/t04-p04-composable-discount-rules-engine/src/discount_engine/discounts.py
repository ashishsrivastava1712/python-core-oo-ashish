"""Composable Discount Rules Engine (Topic 4.4 - Intermediate).

Problem:
    Instead of hardcoding campaign logic with nested ``if`` statements, build
    three higher-order rule factories that return pricing callables:
      - ``percent_off(pct)``: reduces price by ``pct%``
      - ``flat_off(amount)``: subtracts a fixed rupee amount (clamped at 0.0)
      - ``min_price(floor)``: enforces a minimum selling price floor
    Then implement ``apply_discounts(price, rules)`` to run a list of rules
    in sequence.

Approach:
    1. Each factory validates its parameter up front and returns an inner
       closure function ``(price: float) -> float``.
    2. ``apply_discounts`` threads the running price through each rule in
       order and returns the final price rounded to 2 decimal places.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from collections.abc import Callable, Iterable

# Type alias for any pricing rule that takes a price and returns a new price.
DiscountRule = Callable[[float], float]


def percent_off(pct: float) -> DiscountRule:
    """Create a rule that reduces a price by ``pct`` percent.

    Args:
        pct: Discount percentage between 0 and 100 inclusive.

    Returns:
        A callable ``rule(price) -> discounted_price``.

    Raises:
        ValueError: If ``pct`` is outside ``[0, 100]``.
    """
    if not (0.0 <= pct <= 100.0):
        raise ValueError(f"Discount percentage must be in [0, 100], got {pct}.")

    # Inner closure remembers ``pct`` even after percent_off() returns.
    def apply(price: float) -> float:
        return price * (1 - pct / 100)

    return apply


def flat_off(amount: float) -> DiscountRule:
    """Create a rule that subtracts a fixed ``amount`` (never below 0.0).

    Args:
        amount: Non-negative fixed discount amount.

    Returns:
        A callable ``rule(price) -> discounted_price``.

    Raises:
        ValueError: If ``amount`` is negative.
    """
    if amount < 0:
        raise ValueError(f"Flat discount amount cannot be negative, got {amount}.")

    def apply(price: float) -> float:
        # Clamp at 0.0 so a flat coupon can never make a price negative.
        return max(0.0, price - amount)

    return apply


def min_price(floor: float) -> DiscountRule:
    """Create a rule that enforces a minimum selling price ``floor``.

    Args:
        floor: Non-negative minimum allowed price.

    Returns:
        A callable ``rule(price) -> clamped_price``.

    Raises:
        ValueError: If ``floor`` is negative.
    """
    if floor < 0:
        raise ValueError(f"Minimum price floor cannot be negative, got {floor}.")

    floor_value = float(floor)

    def apply(price: float) -> float:
        return max(floor_value, price)

    return apply


def apply_discounts(price: float, rules: Iterable[DiscountRule]) -> float:
    """Apply an ordered sequence of discount rules to an initial price.

    Args:
        price: Starting item price (must be >= 0).
        rules: Iterable of ``DiscountRule`` callables applied left-to-right.

    Returns:
        Final price rounded to 2 decimal places.

    Raises:
        ValueError: If ``price`` is negative.
    """
    if price < 0:
        raise ValueError(f"Initial price cannot be negative, got {price}.")

    # Thread the current price through each rule in pipeline order.
    current_price = float(price)
    for rule in rules:
        current_price = float(rule(current_price))

    return round(current_price, 2)


if __name__ == "__main__":
    campaign_rules = [percent_off(10), flat_off(100), min_price(500)]
    print(apply_discounts(2000, campaign_rules))  # 1700.0
    print(apply_discounts(550, campaign_rules))   # 500.0
