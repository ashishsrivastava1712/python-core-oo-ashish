# 9.2 - Checkout with Card, UPI, and Wallet

## Overview

This package demonstrates duck typing (structural polymorphism) through a checkout pipeline that processes payments across independent payment providers without sharing a base class or branching on concrete types.

## Project Structure

```text
t09-p02-checkout-payment-methods/
├── src/
│   └── payments/
│       ├── __init__.py
│       ├── methods.py
│       └── checkout.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Design and Components

- `CardPayment(card_number)`: Stores only the trailing four digits, applies a 2% fee, and formats a masked receipt string.
- `UpiPayment(upi_id)`: Validates a UPI handle and settles payments with zero fee.
- `WalletPayment(balance)`: Tracks prepaid balance, deducts valid payments, and raises `ValueError` when funds are insufficient.
- `PaymentChannel`: A `typing.Protocol` specifying `pay(amount: float) -> str` for static type checking without requiring inheritance.
- `checkout(methods, amount)`: Calls `pay(amount)` on each provided payment object and returns the list of receipts.

## Example Usage

```python
from payments import CardPayment, UpiPayment, WalletPayment, checkout

channels = [
    CardPayment("482190345678"),
    UpiPayment("rohan@okaxis"),
    WalletPayment(balance=1250.0),
]

for line in checkout(channels, 800.0):
    print(line)
```

Output:

```text
Card ****5678 charged 800.00 (fee 16.00)
UPI rohan@okaxis paid 800.00 (fee 0.00)
Wallet debited 800.00 (balance left 450.00)
```

## Running the CLI

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

To execute with built-in sample data:

```powershell
$env:PYTHONPATH = "src"
python main.py --demo
```

## Concepts Demonstrated

- Duck typing and `typing.Protocol`
- Open-Closed Principle for extensible payment channels
- Independent domain implementations without tight inheritance coupling
- Defensive validation for amounts and balances
