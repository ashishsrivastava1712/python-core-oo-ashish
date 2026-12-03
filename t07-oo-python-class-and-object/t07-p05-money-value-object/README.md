# P05 - Money Value Object

## Problem Overview

Build an immutable `Money` value object backed by `decimal.Decimal` for accurate billing calculations. The model guards against unsafe cross-currency arithmetic and supports rich comparisons, integer scaling, and dictionary/set hashing.

## Package Layout

```text
t07-p05-money-value-object/
├── main.py
├── pyproject.toml
├── requirements.txt
├── README.md
└── src/
    └── money/
        ├── __init__.py
        └── money.py
```

## Design and Behavior

- Implemented with `@dataclass(frozen=True, eq=False)` to guarantee immutability while providing explicit value equality and normalized hashing.
- Validates that `amount` is a finite `Decimal` and normalizes non-empty currency codes to uppercase.
- Raises `CurrencyMismatchError` on addition, subtraction, or ordering comparisons between differing currencies.
- Restricts `*` scaling to integers (explicitly rejecting `bool` values).
- Implements `__add__`, `__sub__`, `__mul__`, `__rmul__`, `__eq__`, `__lt__`, `__le__`, `__gt__`, `__ge__`, `__hash__`, `__repr__`, and `__str__`.

## Usage

Run the billing demonstration:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Run the module smoke test directly:

```powershell
$env:PYTHONPATH = "src"
python -m money.money
```

## Sample Output

```text
Subscription + Addon: Money(324.75, 'INR')
Subscription - Addon: Money(166.25, 'INR')
Quarterly Subscription (x3): Money(736.50, 'INR')
Sorted line items: [Money(79.25, 'INR'), Money(245.50, 'INR')]
Unique charge count in set: 2
Cross-currency guard triggered: Cannot operate across currencies: INR vs USD.
Immutability guard triggered: cannot assign to field 'amount'
```
