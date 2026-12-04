"""Retail Product Catalog package exports.

Problem:
    Expose the immutable `Product` dataclass and `sort_by_price` helper.

Approach:
    Re-export `Product` and `sort_by_price` from `catalog.product`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from catalog.product import Product, sort_by_price

__all__ = ["Product", "sort_by_price"]
