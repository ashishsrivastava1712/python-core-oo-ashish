"""Problem 5.3: E-Commerce Toolkit Package Layout — Discount Module (Medium).

Problem:
    Provide a clean percentage-discount helper inside ``ecom.pricing`` that
    computes the discounted price for an order subtotal.

Approach:
    1. Define ``apply_discount(amount, pct)`` validating that ``amount >= 0``
       and ``0 <= pct <= 100``.
    2. Subtract ``amount * (pct / 100)`` from ``amount`` and round to 2
       decimal places.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations


def apply_discount(amount: float, pct: float) -> float:
    """Apply a percentage discount to ``amount`` and return the net price.

    Args:
        amount: Original amount before discount (must be non-negative).
        pct: Discount percentage in the range ``0`` to ``100``.

    Returns:
        Price after applying the discount, rounded to two decimal places.

    Raises:
        ValueError: If ``amount`` is negative or ``pct`` is outside 0..100.
    """
    # Validate inputs so callers catch invalid discounts immediately.
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if not (0 <= pct <= 100):
        raise ValueError("pct must be between 0 and 100")

    # Subtract the discount fraction from the base amount.
    discounted = amount * (1 - pct / 100)
    return round(float(discounted), 2)
