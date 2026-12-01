# Multi-Warehouse Stock Consolidation

## Problem Overview

Retailers operating multiple fulfillment hubs need an aggregated view of available stock per SKU along with a sorted replenishment list for items that drop to or below a reorder threshold.

This package merges two warehouse inventory dictionaries without mutating either input, sums quantities for overlapping SKUs, preserves warehouse-only SKUs, and returns sorted low-stock SKU identifiers.

## Approach

- Input mappings are validated to prevent negative stock counts or invalid thresholds.
- A shallow copy of the primary warehouse dictionary seeds the consolidated totals.
- Secondary warehouse items are merged using `dict.get(sku, 0)` to safely initialize unseen SKUs while summing shared ones.
- Low-stock SKUs (`quantity <= reorder_threshold`) are filtered and sorted via `sorted()`.

## Sample Usage

```python
from stock_consolidation import merge_warehouse_inventory

north_hub = {"ITEM-101": 12, "ITEM-102": 0, "ITEM-103": 4, "ITEM-105": 3}
south_hub = {"ITEM-101": 6, "ITEM-103": 2, "ITEM-104": 15}

report = merge_warehouse_inventory(north_hub, south_hub, reorder_threshold=6)
# report["combined_stock"] -> {'ITEM-101': 18, 'ITEM-102': 0, 'ITEM-103': 6, 'ITEM-105': 3, 'ITEM-104': 15}
# report["reorder_skus"]   -> ['ITEM-102', 'ITEM-103', 'ITEM-105']
```

## Running the Demo

```powershell
python t02-p03-multi-warehouse-stock-consolidation/src/stock_consolidation/inventory.py
```
