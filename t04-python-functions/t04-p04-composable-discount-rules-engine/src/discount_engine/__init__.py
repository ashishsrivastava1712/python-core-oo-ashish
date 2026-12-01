"""Composable Discount Rules Engine package.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from .discounts import DiscountRule, apply_discounts, flat_off, min_price, percent_off

__all__ = ["DiscountRule", "apply_discounts", "flat_off", "min_price", "percent_off"]
