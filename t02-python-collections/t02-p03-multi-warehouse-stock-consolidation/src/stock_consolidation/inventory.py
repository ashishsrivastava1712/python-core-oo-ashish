"""Multi-Warehouse Stock Consolidation.

Merges SKU inventory mappings from two regional warehouses by summing quantities
for shared SKUs while retaining warehouse-exclusive products. Flags every SKU
whose combined inventory falls at or below a configurable reorder threshold and
returns those SKUs sorted alphabetically.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import TypedDict


class ConsolidationReport(TypedDict):
    """Combined inventory counts and sorted list of SKUs needing replenishment."""

    combined_stock: dict[str, int]
    reorder_skus: list[str]


def _validate_stock_mapping(stock: Mapping[str, int], label: str) -> None:
    """Verify that every SKU quantity in a warehouse mapping is non-negative."""
    # Guard against corrupted negative counts before performing consolidation.
    for sku, count in stock.items():
        if count < 0:
            raise ValueError(
                f"Warehouse '{label}' has negative quantity ({count}) for SKU '{sku}'."
            )


def find_reorder_skus(stock_levels: Mapping[str, int], threshold: int) -> list[str]:
    """Return sorted SKUs whose quantity is at or below the reorder threshold.

    Args:
        stock_levels: Consolidated SKU-to-quantity mapping.
        threshold: Maximum stock count considered low stock (inclusive).

    Returns:
        Alphabetically sorted list of SKU codes requiring restocking.
    """
    # Filter qualifying SKUs in a comprehension and sort for deterministic output.
    return sorted(
        sku for sku, quantity in stock_levels.items() if quantity <= threshold
    )


def merge_warehouse_inventory(
    primary_stock: Mapping[str, int],
    secondary_stock: Mapping[str, int],
    reorder_threshold: int,
) -> ConsolidationReport:
    """Consolidate SKU quantities across two warehouses and flag low-stock items.

    Neither input mapping is mutated; a fresh dictionary is built to hold the
    combined totals.

    Args:
        primary_stock: SKU counts from the first warehouse.
        secondary_stock: SKU counts from the second warehouse.
        reorder_threshold: Reorder level at or below which a SKU is flagged.

    Returns:
        A ConsolidationReport containing 'combined_stock' and 'reorder_skus'.

    Raises:
        ValueError: If reorder_threshold is negative or any warehouse count is
            negative.
    """
    if reorder_threshold < 0:
        raise ValueError("Reorder threshold cannot be negative.")

    _validate_stock_mapping(primary_stock, "primary")
    _validate_stock_mapping(secondary_stock, "secondary")

    # Copy the primary mapping so the caller's original data remains untouched.
    combined_stock: dict[str, int] = dict(primary_stock)

    # Fold secondary warehouse counts into the consolidated dictionary via dict.get().
    for sku, extra_units in secondary_stock.items():
        combined_stock[sku] = combined_stock.get(sku, 0) + extra_units

    reorder_skus = find_reorder_skus(combined_stock, reorder_threshold)
    return {
        "combined_stock": combined_stock,
        "reorder_skus": reorder_skus,
    }


def _run_demo() -> None:
    """Demonstrate stock consolidation across two sample regional warehouses."""
    north_hub = {"ITEM-101": 12, "ITEM-102": 0, "ITEM-103": 4, "ITEM-105": 3}
    south_hub = {"ITEM-101": 6, "ITEM-103": 2, "ITEM-104": 15}
    reorder_limit = 6

    report = merge_warehouse_inventory(north_hub, south_hub, reorder_limit)
    print(f"Combined stock: {report['combined_stock']}")
    print(f"Reorder SKUs  : {report['reorder_skus']}")


if __name__ == "__main__":
    _run_demo()
