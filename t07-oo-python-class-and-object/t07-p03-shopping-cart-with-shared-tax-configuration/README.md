# P03 - Shopping Cart with Shared Tax Configuration

## Problem Overview

Implement a `Cart` class that shares a GST tax rate across all cart instances (`TAX_RATE = 0.18`), maintains per-instance items, exposes computed properties for billing totals, supports batch construction through a classmethod factory, and provides a static formatting utility.

## Package Layout

```text
t07-p03-shopping-cart-with-shared-tax-configuration/
├── main.py
├── pyproject.toml
├── requirements.txt
├── README.md
└── src/
    └── cart/
        ├── __init__.py
        └── cart.py
```

## Design and Behavior

- `Cart.TAX_RATE` stores the shared `0.18` GST rate at the class level.
- `CartItem` captures each immutable line entry (`name`, `unit_price`, `quantity`) with a `line_total` property.
- `add_item(name, price, qty)` validates non-empty names and strictly positive prices and quantities.
- `Cart.from_items(raw_items)` builds a populated cart directly from an iterable of `(name, price, qty)` tuples.
- `Cart.format_money(value)` formats numeric values to two decimal places.
- Computed properties `subtotal`, `tax`, and `total` dynamically derive checkout figures.

## Usage

Run the interactive checkout script:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Run the module demonstration:

```powershell
$env:PYTHONPATH = "src"
python -m cart.cart
```

## Sample Run

```text
Enter number of items: 2

Item 1:
Enter item name: Desk Lamp
Enter item price: 650
Enter quantity: 1

Item 2:
Enter item name: USB-C Cable
Enter item price: 175
Enter quantity: 2

Subtotal: 1000.00
Tax: 180.00
Total: 1180.00
```
