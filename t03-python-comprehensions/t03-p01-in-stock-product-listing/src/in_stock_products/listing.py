"""In-Stock Product Listing (Topic 3.1 - Easy).

Problem:
    Given a list of product dictionaries with ``name`` and ``stock`` keys,
    return a list of upper-cased names for products that are currently in
    stock (``stock > 0``) using a single clean list comprehension.

Approach:
    1. Filter each product dictionary with the condition ``item["stock"] > 0``.
    2. Transform each matching product's name using ``.upper()`` inside one
       readable list comprehension.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from typing import Any


def in_stock_names(products: list[dict[str, Any]]) -> list[str]:
    """Return upper-cased names of all products with positive stock.

    Args:
        products: List of product dictionaries containing ``name`` and ``stock``.

    Returns:
        List of upper-cased product names where ``stock > 0``.
    """
    # Filter to in-stock items and uppercase their names in a single comprehension.
    return [item["name"].upper() for item in products if item["stock"] > 0]


if __name__ == "__main__":
    sample_products: list[dict[str, Any]] = [
        {"name": "laptop", "stock": 5},
        {"name": "keyboard", "stock": 0},
        {"name": "mouse", "stock": 12},
    ]
    print(in_stock_names(sample_products))
