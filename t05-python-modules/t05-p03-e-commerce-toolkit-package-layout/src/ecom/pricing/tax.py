"""Problem 5.3: E-Commerce Toolkit Package Layout — Tax Module (Medium).

Problem:
    Provide a reusable GST (Goods and Services Tax) calculator inside the
    ``ecom.pricing`` subpackage so pricing logic stays cleanly separated from
    inventory management.

Approach:
    1. Define ``gst(amount, rate=0.18)`` which validates non-negative inputs
       and returns ``round(amount * rate, 2)``.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

DEFAULT_GST_RATE: float = 0.18


def gst(amount: float, rate: float = DEFAULT_GST_RATE) -> float:
    """Calculate the GST tax amount for a given base price.

    Args:
        amount: Base price before tax (must be non-negative).
        rate: Tax rate expressed as a decimal (default ``0.18`` for 18%).

    Returns:
        Calculated GST amount rounded to two decimal places.

    Raises:
        ValueError: If ``amount`` or ``rate`` is negative.
    """
    # Guard against negative amounts or tax rates.
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if rate < 0:
        raise ValueError("rate must be non-negative")

    # Compute tax and round to 2 decimals for clean currency representation.
    return round(float(amount * rate), 2)
