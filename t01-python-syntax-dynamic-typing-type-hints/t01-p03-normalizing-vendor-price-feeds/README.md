# P03 - Normalizing Vendor Price Feeds

## Problem Overview

External supplier feeds frequently mix data formats such as integers, floating-point numbers, comma-separated strings, and missing (`None`) values. This package normalizes raw price entries into standardized two-decimal `Decimal` values.

## Requirements

- Accept `int`, `float`, `str`, `Decimal`, or `None`.
- Strip spaces and comma separators from string prices.
- Quantize valid prices to two decimal places using `ROUND_HALF_UP`.
- Preserve missing prices as `None` (including blank strings).
- Reject booleans and unsupported types with `TypeError`, and reject malformed strings or non-finite values with `ValueError`.

## Approach

- `parse_vendor_price` performs explicit runtime type checks (rejecting `bool` before `int`), converts `float` via `str()` to prevent binary precision artifacts, and sanitizes string values before constructing a `Decimal`.
- `normalize_price_feed` applies `parse_vendor_price` across a sequence while preserving item order.

## Package Structure

```text
t01-p03-normalizing-vendor-price-feeds/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── vendor_price/
        ├── __init__.py
        └── normalize.py
```

## Usage

Run the built-in demonstration from the Topic 1 directory:

```powershell
python t01-p03-normalizing-vendor-price-feeds/src/vendor_price/normalize.py
```

Or import directly:

```python
from vendor_price import normalize_price_feed

cleaned = normalize_price_feed([1250, 89.75, " 3,450.5 ", " 199 ", None, "0.499"])
```

## Sample Output

```text
Normalized Vendor Price Feed:
  1250           -> Decimal('1250.00')
  89.75          -> Decimal('89.75')
  ' 3,450.5 '    -> Decimal('3450.50')
  ' 199 '        -> Decimal('199.00')
  None           -> None
  '0.499'        -> Decimal('0.50')
```

## Quality Checks

```powershell
ruff check t01-p03-normalizing-vendor-price-feeds/src
black --check t01-p03-normalizing-vendor-price-feeds/src
mypy t01-p03-normalizing-vendor-price-feeds/src
```
