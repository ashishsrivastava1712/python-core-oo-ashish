# 9.5 - Multi-Country Tax Calculators

## Overview

This package implements a multi-jurisdiction tax engine for a global SaaS platform using the Strategy Design Pattern combined with a decorator-driven policy registry and exact `Decimal` arithmetic.

When Topic 7's `money` package is present on `PYTHONPATH`, the package reuses its immutable `Money` value object directly; otherwise, a compatible immutable `Money` fallback keeps the package self-contained.

## Project Structure

```text
t09-p05-multi-country-tax-calculators/
├── src/
│   └── tax/
│       ├── __init__.py
│       ├── base.py
│       ├── registry.py
│       ├── policies.py
│       └── calculator.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Registered Tax Policies

| Region Code | Policy Class | Tax Type | Rate |
|---|---|---|---:|
| `IN` | `IndiaTax` | GST | 18.00% |
| `AE` | `UaeTax` | VAT | 5.00% |
| `US-CA` | `CaliforniaTax` | State Sales Tax | 7.25% |

Unregistered regions raise `UnknownRegionError`.

## Example Usage

```python
from decimal import Decimal
from tax import Money, tax_for

print(tax_for("IN", Money(Decimal("2500.00"), "INR")))     # Money(450.00, 'INR')
print(tax_for("AE", Money(Decimal("1800.00"), "AED")))     # Money(90.00, 'AED')
print(tax_for("US-CA", Money(Decimal("1200.00"), "USD")))  # Money(87.00, 'USD')
```

## Running the Demo

With Topic 7 `Money` on `PYTHONPATH`:

```powershell
$env:PYTHONPATH = "src;..\..\t07-oo-python-class-and-object\t07-p05-money-value-object\src"
python main.py
```

Or standalone from the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Concepts Demonstrated

- Strategy Design Pattern with `TaxPolicy` ABC
- Declarative class registration via `@register(region)`
- Exact `Decimal` rounding (`ROUND_HALF_UP`)
- Custom domain exceptions (`UnknownRegionError`)
- Cross-package value object reuse
