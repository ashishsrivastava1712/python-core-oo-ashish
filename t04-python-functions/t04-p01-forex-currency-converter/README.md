# 4.1 - Forex Currency Converter

**Difficulty:** Easy

## Industry Scenario
A travel-booking platform displays fares in a traveller's local currency and optionally deducts a service fee applied by the payment partner.

## Problem Statement
Implement a function with the following signature:

```python
convert(amount, from_cur="USD", to_cur="INR", rates=None, *, fee_pct=0.0)
```

Requirements:
- Provide a default exchange-rate table where `1 USD = 83.0 INR`.
- Make `fee_pct` a keyword-only argument defaulting to `0.0`.
- Support overriding the exchange-rate table with a custom mapping.
- Reject negative amounts, out-of-range fee percentages (`< 0` or `> 100`), and unsupported or non-positive currency rates with `ValueError`.
- Return the net converted amount rounded to 2 decimal places.

## Design Approach
- `DEFAULT_USD_RATES` stores reference rates relative to `1.0 USD`, allowing conversion between any two supported currencies by bridging through the shared base currency.
- A private `_lookup_rate` helper normalizes currency codes to uppercase and validates both presence and positivity.
- `fee_pct` is declared after `*` so callers cannot accidentally pass it positionally.

## Usage

Run the demonstration script:

```powershell
uv run --active python src/forex_converter/converter.py
```

Or import directly in Python:

```python
from forex_converter import convert

print(f"{convert(100):.2f}")               # 8300.00
print(f"{convert(100, fee_pct=1.5):.2f}")  # 8175.50
```

## Sample Output

```text
100 USD -> INR (no fee): 8300.00
100 USD -> INR (1.5% fee): 8175.50
250 EUR -> INR (1.0% fee): 22328.80
500 GBP -> USD (0.5% fee): 629.75
```
