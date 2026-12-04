# Retail Product Catalog

## Overview

This package models retail catalog items with an immutable Python dataclass. Using `@dataclass(frozen=True, slots=True)`, each `Product` instance stores a validated SKU, display name, and non-negative price that cannot be mutated after creation.

## Approach

- **`Product` (`src/catalog/product.py`)**: A frozen, slotted dataclass holding `sku`, `name`, and `price`, with `__post_init__` checks preventing blank identifiers or negative prices.
- **`sort_products_by_price`**: Returns a price-sorted copy of any sequence of `Product` instances, breaking ties alphabetically by product name.
- **Immutability Demonstration (`main.py`)**: Sorts a sample hardware catalog and verifies that attempting to reassign `price` triggers `dataclasses.FrozenInstanceError`.

## Project Layout

```text
t10-p01-retail-product-catalog/
├── src/
│   └── catalog/
│       ├── __init__.py
│       └── product.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Usage

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Sample Output

```text
['HDMI Adapter', 'Wireless Trackpad', 'Ergonomic Keyboard']
  [HDW-101] HDMI Adapter - $14.50
  [HDW-204] Wireless Trackpad - $49.00
  [HDW-309] Ergonomic Keyboard - $89.95
FrozenInstanceError: cannot assign to field 'price'
```
