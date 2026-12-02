"""Composable Discount Rules Engine package.

Exposes closure-based discount rule factories (`percent_off`, `flat_off`,
`min_price`), the `DiscountRule` callable type alias, and the `apply_discounts`
pipeline runner.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from discount_engine.discounts import (
    DiscountRule,
    apply_discounts,
    flat_off,
    min_price,
    percent_off,
)

__all__ = [
    "DiscountRule",
    "apply_discounts",
    "flat_off",
    "min_price",
    "percent_off",
]
