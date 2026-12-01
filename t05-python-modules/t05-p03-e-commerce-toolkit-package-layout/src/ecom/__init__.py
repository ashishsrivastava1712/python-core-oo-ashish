"""Problem 5.3: E-Commerce Toolkit Package Layout — Package Root (Medium).

Problem:
    Organize an e-commerce toolkit into clean subpackages (``pricing`` and
    ``inventory``) while offering a convenient top-level ``calculate_total``
    helper directly from ``ecom``.

Approach:
    1. Import ``gst``, ``apply_discount``, ``is_in_stock``, and
       ``reserve_stock`` using relative imports from the subpackages.
    2. Implement ``calculate_total(prices, gst_rate=0.18, discount_pct=0.0)``
       which sums prices, applies the optional discount, adds GST, and
       returns the final total.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

# Relative imports connect the subpackages without hardcoding top-level paths.
from .inventory.stock import is_in_stock, reserve_stock
from .pricing.discount import apply_discount
from .pricing.tax import gst


def calculate_total(
    prices: list[float],
    gst_rate: float = 0.18,
    discount_pct: float = 0.0,
) -> float:
    """Compute final payable amount after optional discount and GST.

    Args:
        prices: List of item prices to sum.
        gst_rate: GST rate as a decimal (default ``0.18``).
        discount_pct: Optional discount percentage between 0 and 100.

    Returns:
        Final payable total rounded to two decimal places.
    """
    # Step 1: Sum all item prices into a raw subtotal.
    subtotal = float(sum(prices))

    # Step 2: Apply discount (if any) before computing tax.
    discounted = apply_discount(subtotal, discount_pct)

    # Step 3: Add GST on the discounted amount and return the final total.
    tax_amount = gst(discounted, rate=gst_rate)
    return round(discounted + tax_amount, 2)


__all__ = [
    "apply_discount",
    "calculate_total",
    "gst",
    "is_in_stock",
    "reserve_stock",
]
