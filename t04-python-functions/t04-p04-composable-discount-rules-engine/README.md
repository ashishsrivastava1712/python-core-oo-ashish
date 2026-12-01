# 4.4 - Composable Discount Rules Engine

**Difficulty:** Intermediate

## Industry Scenario
An e-commerce marketing team launches new promotional campaigns every week. Instead of adding campaign-specific conditional branches into checkout code, engineers compose small, reusable pricing rule functions into ordered pipelines.

## Problem Statement
Create three rule factories that return `DiscountRule` callables (`Callable[[float], float]`):
- `percent_off(pct)` - reduces the price by a percentage (`0 <= pct <= 100`).
- `flat_off(amount)` - subtracts a fixed non-negative amount (clamped at `0.0`).
- `min_price(floor)` - enforces a non-negative minimum selling price.

Implement `apply_discounts(price, rules)` to evaluate each rule in order and return the final price rounded to 2 decimal places.

## Design Approach
- Each factory validates its configuration eagerly at rule-creation time and captures the validated parameters in a closure.
- `apply_discounts` accepts any `Iterable[DiscountRule]`, threading the running total cleanly through each step so rules can be reordered or reused across campaigns.

## Usage

Run the demonstration script:

```powershell
uv run --active python src/discount_engine/discounts.py
```

Or import in Python:

```python
from discount_engine import apply_discounts, flat_off, min_price, percent_off

rules = [percent_off(10), flat_off(100), min_price(500)]
print(apply_discounts(2000.0, rules))  # 1700.0
print(apply_discounts(550.0, rules))   # 500.0
```

## Sample Output

```text
Festive campaign on 2000.0 -> 1700.00
Festive campaign on 550.0 (floor triggered) -> 500.00
Clearance campaign on 1200.0 -> 750.00
Clearance campaign on 480.0 (floor triggered) -> 300.00
```
