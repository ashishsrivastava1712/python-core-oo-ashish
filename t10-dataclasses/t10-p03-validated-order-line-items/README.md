# Order with Validated Line Items

## Overview

This package implements order and line-item models with Python dataclasses. Every `LineItem` validates its SKU, quantity, and unit price during initialization via `__post_init__`, while `Order` exposes computed properties for the order total and cumulative unit count.

## Approach

- **`LineItem` (`src/orders/models.py`)**: A frozen, slotted dataclass enforcing `qty > 0`, `unit_price >= 0`, and non-empty `sku` in `__post_init__`. Exposes a `subtotal` property.
- **`Order` (`src/orders/models.py`)**: Aggregates a list of `LineItem` instances initialized safely via `field(default_factory=list)` and exposes `total` and `total_units` properties.
- **Validation Demo (`main.py`)**: Builds a valid order, prints its computed total, and catches `ValueError` for invalid quantity and price inputs.

## Project Layout

```text
t10-p03-validated-order-line-items/
├── src/
│   └── orders/
│       ├── __init__.py
│       └── models.py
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
Order ORD-2026-410 (5 units): 497.5
ValueError: qty must be positive for sku CHAIR-04
ValueError: unit_price cannot be negative for sku MAT-09
```
