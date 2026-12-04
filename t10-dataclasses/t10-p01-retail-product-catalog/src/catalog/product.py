"""Problem 10.1: Retail Product Catalog Records — Product Dataclass (Easy).

Problem:
    A retail catalog stores immutable product records (`sku`, `name`, `price`).
    Records should get clean `__init__`, `__repr__`, and equality for free,
    and must raise `FrozenInstanceError` if anyone tries to mutate a field
    after creation.

Approach:
    1. Decorate `Product` with `@dataclass(frozen=True)` so Python generates
       boilerplate methods automatically and enforces immutability.
    2. Provide a simple helper `sort_by_price(products)` that returns products
       ordered from lowest to highest price.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """Immutable retail product record with SKU, name, and unit price."""

    sku: str
    name: str
    price: float | int


def sort_by_price(products: list[Product]) -> list[Product]:
    """Return a new list of products sorted in ascending order of price.

    Args:
        products: List of `Product` records to sort.

    Returns:
        New list of `Product` instances ordered by `price` ascending.
    """
    return sorted(products, key=lambda product: product.price)
