# P01 - Electricity Bill by Tariff Slabs

## Problem Overview

Compute a monthly household electricity statement from total units consumed using progressive pricing tiers and a fixed meter charge.

## Tariff Rules

| Consumption Tier | Unit Rate |
| --- | ---: |
| First 100 units (0 to 100) | Free |
| Next 100 units (101 to 200) | INR 2.50 per unit |
| Above 200 units (201+) | INR 4.00 per unit |

- Fixed monthly charge: INR 50.00
- Negative or non-integer unit values are rejected.

## Approach

- `compute_energy_charge` validates the integer input and evaluates the tiered tariff using `if`/`elif`/`else` logic with `Decimal` arithmetic.
- `generate_electricity_bill` combines the energy charge and fixed monthly fee into an immutable `ElectricityStatement` dataclass.
- `format_bill_summary` produces a clean, two-decimal formatted receipt for console output.

## Package Structure

```text
t01-p01-electricity-bill-by-tariff-slabs/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── electricity_bill/
        ├── __init__.py
        └── billing.py
```

## Usage

Run the interactive CLI from the Topic 1 directory:

```powershell
python t01-p01-electricity-bill-by-tariff-slabs/src/electricity_bill/billing.py
```

Or import the calculation functions directly:

```python
from electricity_bill import generate_electricity_bill, format_bill_summary

statement = generate_electricity_bill(325)
print(format_bill_summary(statement))
```

## Sample Run

Input:

```text
Enter electricity units consumed: 325
```

Output:

```text
Units consumed : 325
Energy charge  : 750.00
Fixed charge   : 50.00
Total payable  : 800.00
```

## Quality Checks

```powershell
ruff check t01-p01-electricity-bill-by-tariff-slabs/src
black --check t01-p01-electricity-bill-by-tariff-slabs/src
mypy t01-p01-electricity-bill-by-tariff-slabs/src
```
