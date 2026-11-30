"""Multi-Warehouse Stock Consolidation (Topic 2.3 - Easy).

Problem:
    Two regional warehouses maintain independent SKU-to-quantity inventory
    dictionaries. Merge both dictionaries by summing quantities for matching
    SKUs, and identify all SKUs whose consolidated stock is at or below a
    given ``reorder_level``.

Approach:
    1. Copy ``wh_a`` into a new ``merged`` dictionary so the caller's input
       dictionaries are never mutated.
    2. Iterate over ``wh_b`` and add each SKU's quantity using
       ``merged.get(sku, 0) + qty``.
    3. Build a sorted list of SKUs where ``qty <= reorder_level``.
    4. Return ``(merged, low_stock)``.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations


def consolidate_stock(
    wh_a: dict[str, int],
    wh_b: dict[str, int],
    reorder_level: int,
) -> tuple[dict[str, int], list[str]]:
    """Merge two warehouse stock dictionaries and find low-stock SKUs.

    Args:
        wh_a: Inventory mapping ``{sku: quantity}`` for Warehouse A.
        wh_b: Inventory mapping ``{sku: quantity}`` for Warehouse B.
        reorder_level: Threshold at or below which a SKU needs reordering.

    Returns:
        A tuple ``(merged, low_stock)`` where ``merged`` holds combined SKU
        quantities and ``low_stock`` is a sorted list of SKUs with
        ``quantity <= reorder_level``.
    """
    # Start with a fresh copy of Warehouse A so neither input dict is modified.
    merged: dict[str, int] = dict(wh_a)

    # Add quantities from Warehouse B, defaulting missing SKUs to 0.
    for sku, qty in wh_b.items():
        merged[sku] = merged.get(sku, 0) + qty

    # Identify all SKUs at or below the reorder threshold, sorted alphabetically.
    low_stock = sorted(
        sku for sku, qty in merged.items() if qty <= reorder_level
    )

    return merged, low_stock


if __name__ == "__main__":
    wh_a = {"SKU1": 10, "SKU2": 0, "SKU3": 5}
    wh_b = {"SKU1": 4, "SKU3": 2, "SKU4": 9}
    reorder_level = 7

    merged_stock, reorder_skus = consolidate_stock(wh_a, wh_b, reorder_level)
    print(f"merged = {merged_stock}")
    print(f"low_stock = {reorder_skus}")
