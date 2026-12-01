# T03-P01: In-Stock Product Listing

**Difficulty:** Easy

## Problem Overview

An online storefront needs a concise banner listing that includes only products currently available in inventory, with every product title normalized to uppercase.

## Approach

1. Define a `CatalogItem` `TypedDict` enforcing `name: str` and `stock: int`.
2. Guard against invalid negative stock figures before transformation.
3. Use a single list comprehension to filter items with `stock > 0` and convert each cleaned product name to uppercase.

## Sample Input

```python
[
    {"name": "Mechanical Keyboard", "stock": 14},
    {"name": "USB-C Hub", "stock": 0},
    {"name": "Monitor Stand", "stock": 7},
    {"name": "Desk Lamp", "stock": 0},
    {"name": "Wireless Headset", "stock": 3},
]
```

## Sample Output

```python
["MECHANICAL KEYBOARD", "MONITOR STAND", "WIRELESS HEADSET"]
```

## Running the Module

```powershell
$env:PYTHONPATH = "src"
python -m in_stock_products.listing
```

Or run directly:

```powershell
python src/in_stock_products/listing.py
```
