# T05-P03: E-Commerce Toolkit Package Layout

## Overview
Demonstrates organizing a Python package into domain-focused subpackages (`ecom.pricing` and `ecom.inventory`) while presenting a clean, cohesive public API through `ecom/__init__.py` using relative imports.

## Package Layout
```text
src/
└── ecom/
    ├── __init__.py          # Public API & calculate_total()
    ├── inventory/
    │   ├── __init__.py
    │   └── stock.py         # is_in_stock(), can_fulfill()
    └── pricing/
        ├── __init__.py
        ├── discount.py      # apply_discount()
        └── tax.py           # gst(), DEFAULT_GST_RATE
```

## Example Usage
From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python -c "from ecom import calculate_total; print(calculate_total([1200, 800], discount_rate=0.10, gst_rate=0.18))"
python -c "from ecom.pricing.tax import gst; print(gst(1500))"
python -c "from ecom.inventory import is_in_stock, can_fulfill; print(is_in_stock(4), can_fulfill(4, 3))"
```
