# Topic 1 - Python Syntax, Dynamic Typing, and Type Hints

## Overview

This topic covers core Python syntax, dynamic typing, static type annotations, decimal-based monetary calculations, input normalization, and runtime payload validation using the standard `typing` module.

Each problem is organized as a standalone `src/`-layout Python package with strict typing configuration, development tooling metadata, and a runnable entry point.

## Learning Objectives

- Structure modular Python functions with clear type hints and return annotations.
- Perform exact currency calculations using `decimal.Decimal` and explicit rounding.
- Validate user and external inputs defensively against invalid types and ranges.
- Model constrained values and structured records using `Literal`, `TypedDict`, and frozen dataclasses.
- Inspect type hints at runtime using `get_type_hints`, `get_origin`, and `get_args`.
- Maintain consistent formatting and static analysis using Ruff, Black, and Mypy.

## Directory Layout

```text
t01-python-syntax-dynamic-typing-type-hints/
├── README.md
├── t01-p01-electricity-bill-by-tariff-slabs/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── electricity_bill/
│           ├── __init__.py
│           └── billing.py
├── t01-p02-employee-payslip-generator/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── employee_payslip/
│           ├── __init__.py
│           └── payslip.py
├── t01-p03-normalizing-vendor-price-feeds/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── vendor_price/
│           ├── __init__.py
│           └── normalize.py
├── t01-p04-type-safe-courier-rate-calculator/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/
│       └── courier_rate/
│           ├── __init__.py
│           └── calculator.py
└── t01-p05-webhook-payload-validator-using-type-hints/
    ├── README.md
    ├── pyproject.toml
    ├── requirements-dev.txt
    └── src/
        └── payment_validator/
            ├── __init__.py
            └── validator.py
```

## Problems Included

| Problem | Package | Summary |
| --- | --- | --- |
| `t01-p01-electricity-bill-by-tariff-slabs` | `electricity_bill` | Computes residential electricity charges across tiered consumption slabs with a fixed monthly fee. |
| `t01-p02-employee-payslip-generator` | `employee_payslip` | Generates itemized employee payslips from basic pay, HRA percentage, and PF contribution rate. |
| `t01-p03-normalizing-vendor-price-feeds` | `vendor_price` | Normalizes heterogeneous vendor prices (int, float, formatted string, Decimal, or None) into two-decimal `Decimal` values. |
| `t01-p04-type-safe-courier-rate-calculator` | `courier_rate` | Calculates shipping charges with `Literal`-typed service tiers, delivery zones, and optional insurance. |
| `t01-p05-webhook-payload-validator-using-type-hints` | `payment_validator` | Validates incoming payment webhook payloads against a `TypedDict` schema using runtime type introspection. |

## Running a Problem

From inside the topic directory, run any module directly with Python 3.10+:

```powershell
python t01-p01-electricity-bill-by-tariff-slabs/src/electricity_bill/billing.py
python t01-p02-employee-payslip-generator/src/employee_payslip/payslip.py
python t01-p03-normalizing-vendor-price-feeds/src/vendor_price/normalize.py
python t01-p04-type-safe-courier-rate-calculator/src/courier_rate/calculator.py
python t01-p05-webhook-payload-validator-using-type-hints/src/payment_validator/validator.py
```

## Author

Ashish Srivastava

## Verification Notes (rev 33)

All problem modules under this topic have been syntax-checked and verified cleanly.
