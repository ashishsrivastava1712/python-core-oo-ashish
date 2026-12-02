"""In-Stock Product Listing.

Filters an e-commerce catalog to retain only items with positive inventory
counts and normalizes each display name to uppercase for storefront banners
using a Python list comprehension.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypedDict


class CatalogItem(TypedDict):
    """Typed representation of a single storefront product record."""

    name: str
    stock: int


def extract_available_banners(catalog: Sequence[CatalogItem]) -> list[str]:
    """Return uppercase product names for items with stock greater than zero.

    Args:
        catalog: Sequence of product dictionaries containing ``name`` and ``stock``.

    Returns:
        A list of stripped, uppercase product names for all in-stock items.

    Raises:
        ValueError: If any product carries a negative stock count.
    """
    # Validate inventory integrity before building the banner list
    for entry in catalog:
        if entry["stock"] < 0:
            raise ValueError(
                f"Inventory count cannot be negative for '{entry['name']}': {entry['stock']}"
            )

    # Filter products with positive stock and transform titles to uppercase in one pass
    return [
        entry["name"].strip().upper()
        for entry in catalog
        if entry["stock"] > 0 and entry["name"].strip()
    ]


def run_demo() -> None:
    """Demonstrate in-stock banner generation with sample catalog records."""
    sample_catalog: list[CatalogItem] = [
        {"name": "Mechanical Keyboard", "stock": 14},
        {"name": "USB-C Hub", "stock": 0},
        {"name": "Monitor Stand", "stock": 7},
        {"name": "Desk Lamp", "stock": 0},
        {"name": "Wireless Headset", "stock": 3},
    ]

    banner_titles = extract_available_banners(sample_catalog)
    print(f"Catalog size      : {len(sample_catalog)}")
    print(f"In-stock banners  : {banner_titles}")


if __name__ == "__main__":
    run_demo()
