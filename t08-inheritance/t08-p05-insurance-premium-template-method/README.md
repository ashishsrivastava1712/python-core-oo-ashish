# P05 - Insurance Premium Engine with Template Method

## Overview

This package implements an insurance premium calculation engine using Python abstract base classes (`abc.ABC`) and the Template Method design pattern. `Policy` enforces the invariant premium pipeline (`base_premium() + risk_loading() - discounts()`), while concrete policy types supply product-specific pricing steps.

## Package Layout

```text
t08-p05-insurance-premium-template-method/
|-- src/
|   `-- insurance/
|       |-- __init__.py
|       |-- health.py
|       |-- motor.py
|       `-- policy.py
|-- main.py
|-- pyproject.toml
|-- requirements.txt
`-- README.md
```

## Pricing Rules

- `Policy(ABC)`: Locks the calculation workflow inside `@final def premium()` and declares abstract hooks `base_premium()`, `risk_loading()`, and `discounts()`.
- `HealthPolicy(Policy)`:
  - Base premium: 1% of `sum_insured`.
  - Risk loading: +20% of base when `age >= 40`, plus +30% of base when `is_smoker` is `True`.
  - Discounts: Rs. 0.
- `MotorPolicy(Policy)`:
  - Base premium: 3% of `idv` (Insured Declared Value).
  - Risk loading: Rs. 0.
  - Discounts: `ncb_percent` (No Claim Bonus) deducted from the base premium.

## Sample Output

```text
Health Policy (Age 42, Smoker, Rs. 8,00,000):
  Base premium : Rs. 8,000.00
  Risk loading : Rs. 4,000.00
  Discounts    : Rs. 0.00
  Final premium: Rs. 12,000.00

Motor Policy (IDV Rs. 7,50,000, 25% NCB):
  Base premium : Rs. 22,500.00
  Risk loading : Rs. 0.00
  Discounts    : Rs. 5,625.00
  Final premium: Rs. 16,875.00
```

## Running the Program

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```
