# T05-P04: Payment Provider Loader from Configuration

## Overview
Shows how to load pluggable payment gateway modules dynamically at runtime from configuration values using `importlib` and `pkgutil`, avoiding hard-coded `if/elif` dispatch chains while rejecting unknown or malformed provider names safely.

## Package Layout
```text
src/
└── payments/
    ├── __init__.py          # Public exports: get_provider, list_available_providers, ProviderNotFoundError
    ├── loader.py            # Dynamic provider discovery, validation, and import logic
    └── providers/
        ├── __init__.py
        ├── razorpay.py      # charge(amount) -> Razorpay receipt
        └── stripe.py        # charge(amount) -> Stripe receipt
```

## Example Usage
From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python -m payments.loader
```

Or directly from Python:

```powershell
$env:PYTHONPATH = "src"
python -c "from payments import get_provider; cfg = {'provider': 'razorpay'}; print(get_provider(cfg['provider']).charge(500))"
```
