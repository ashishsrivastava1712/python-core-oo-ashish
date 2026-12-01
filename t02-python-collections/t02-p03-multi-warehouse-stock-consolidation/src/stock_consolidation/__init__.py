"""Multi-Warehouse Stock Consolidation package.

Exposes inventory merging and low-stock reporting helpers for combining SKU
counts across two warehouses without mutating source dictionaries.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from stock_consolidation.inventory import (
    ConsolidationReport,
    find_reorder_skus,
    merge_warehouse_inventory,
)

__all__ = [
    "ConsolidationReport",
    "find_reorder_skus",
    "merge_warehouse_inventory",
]
