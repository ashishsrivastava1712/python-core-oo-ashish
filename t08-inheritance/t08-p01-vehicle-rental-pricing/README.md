# P01 - Vehicle Rental Pricing

## Overview

This package models a vehicle rental pricing hierarchy using single inheritance in Python. Common vehicle state and base tariff logic reside in `Vehicle`, while `Car` and `Bike` specialize daily rates and surcharges through `super()`.

## Package Layout

```text
t08-p01-vehicle-rental-pricing/
|-- src/
|   `-- vehicle/
|       |-- __init__.py
|       `-- vehicle.py
|-- main.py
|-- pyproject.toml
|-- requirements.txt
`-- README.md
```

## Design Details

- `Vehicle`: Stores a validated model name and positive `daily_rate`, and calculates base charges in `rent_cost(days)`.
- `Car(Vehicle)`: Sets a default daily rate of Rs. 2,000 and adds a mandatory daily insurance fee of Rs. 300 by extending `super().rent_cost(days)`.
- `Bike(Vehicle)`: Sets a default daily rate of Rs. 500 and inherits `rent_cost(days)` directly with no extra fees.

## Sample Calculation

For a 4-day booking:

- Car (`Honda City`): `(2000 + 300) * 4 = Rs. 9200`
- Bike (`Pulsar 150`): `500 * 4 = Rs. 2000`

## Running the Program

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Pass `--demo` to run the built-in sample without interactive prompts:

```powershell
$env:PYTHONPATH = "src"
python main.py --demo
```
