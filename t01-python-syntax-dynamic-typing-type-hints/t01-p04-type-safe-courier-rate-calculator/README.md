# P04 - Type-Safe Courier Rate Calculator

## Problem Overview

Calculate courier shipment charges using constrained `Literal` types for service tier and delivery zone, positive parcel weight validation, and optional transit insurance.

## Pricing Rules

- Standard service: `40 + (12 * weight_kg)`
- Express service: `90 + (20 * weight_kg)`
- National delivery multiplier: `1.5x` (local delivery is `1.0x`)
- Optional transit insurance: `+2%` (`* 1.02`) on the zone-adjusted cost
- Parcel weight must be strictly positive (`> 0`).

## Approach

- `ServiceTier` and `DeliveryZone` are modeled with `typing.Literal` for static verification by Mypy.
- `estimate_courier_charge` enforces both static annotations and defensive runtime validation before computing exact `Decimal` charges rounded to two decimal places.
- `run_rate_calculator_cli` prompts for shipment details and prints the final rate.

## Package Structure

```text
t01-p04-type-safe-courier-rate-calculator/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── courier_rate/
        ├── __init__.py
        └── calculator.py
```

## Usage

Run interactively from the Topic 1 directory:

```powershell
python t01-p04-type-safe-courier-rate-calculator/src/courier_rate/calculator.py
```

Or invoke directly from Python:

```python
from decimal import Decimal
from courier_rate import estimate_courier_charge

cost = estimate_courier_charge("express", Decimal("3.5"), "national", insured=True)
print(f"{cost:.2f}")
```

## Sample Run

Input:

```text
Service tier (standard/express): express
Package weight (kg): 3.5
Delivery zone (local/national): national
Add transit insurance? (yes/no): yes
```

Output:

```text
Courier cost: 244.80
```

## Quality Checks

```powershell
ruff check t01-p04-type-safe-courier-rate-calculator/src
black --check t01-p04-type-safe-courier-rate-calculator/src
mypy t01-p04-type-safe-courier-rate-calculator/src
```
