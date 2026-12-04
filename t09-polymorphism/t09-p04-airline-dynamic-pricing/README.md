# 9.4 - Airline Dynamic Pricing Strategies

## Overview

This package models an airline fare engine using the Strategy Design Pattern. Independent pricing rules implement a shared abstract interface and can be composed in any sequence without modifying the fare calculator.

## Project Structure

```text
t09-p04-airline-dynamic-pricing/
├── src/
│   └── pricing/
│       ├── __init__.py
│       ├── base.py
│       ├── strategies.py
│       └── calculator.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Pricing Rules

- `PricingStrategy`: Abstract base class requiring `apply(fare, days_to_departure, loyalty_tier) -> float`.
- `EarlyBird`: Applies a 15% discount when `days_to_departure > 60`.
- `LastMinute`: Applies a 40% surcharge when `days_to_departure <= 7`.
- `Loyalty`: Applies a 5% discount when `loyalty_tier` is `"gold"` (case-insensitive).
- `price(base_fare, days_to_departure, loyalty_tier, strategies)`: Validates inputs, chains each strategy sequentially, and returns the fare rounded to two decimal places.

## Example Calculation

```python
from pricing import EarlyBird, LastMinute, Loyalty, price

pipeline = [EarlyBird(), LastMinute(), Loyalty()]
fare = price(base_fare=7200.0, days_to_departure=4, loyalty_tier="gold", strategies=pipeline)
print(f"{fare:.2f}")  # 9576.00
```

Step-by-step breakdown:

1. Base fare: `7200.00`
2. `EarlyBird`: unchanged (4 days is not more than 60 days)
3. `LastMinute`: `7200.00 * 1.40 = 10080.00`
4. `Loyalty`: `10080.00 * 0.95 = 9576.00`

## Running the CLI

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

To run non-interactively with built-in sample parameters:

```powershell
$env:PYTHONPATH = "src"
python main.py --demo
```

## Concepts Demonstrated

- Strategy Design Pattern
- Abstract Base Classes and method overriding
- Ordered pipeline composition
- Clean separation between orchestration and business rules
