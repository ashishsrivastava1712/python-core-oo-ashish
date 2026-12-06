# T11-P02: Safe CSV Upload Processing

## Problem Statement

Ingest a batch CSV file of payment records while isolating bad rows instead of
aborting the entire upload, preserving precise currency totals, and guaranteeing
cleanup of temporary processing locks even when unexpected errors occur.

## Approach

- Define a domain-specific exception (`MalformedPaymentAmountError`) and wrap
  low-level `Decimal` conversion errors using `raise ... from exc`.
- Use Python's `csv.DictReader` inside a `with` context manager to ensure the
  underlying file handle is closed cleanly.
- Track exact 1-based CSV line numbers (starting at line 2 after the header)
  for every rejected row while accumulating valid `Decimal` amounts.
- Create a `.lock` file before processing and delete it unconditionally inside
  a `try/finally` block.

## Project Layout

```text
t11-p02-safe-csv-upload/
├── src/
│   └── payments/
│       ├── __init__.py
│       └── processor.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Usage

Run with the built-in temporary sample dataset:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Or pass an existing CSV file path:

```powershell
$env:PYTHONPATH = "src"
python main.py path/to/payments.csv
```

### Sample CSV Input

```csv
id,amount
INV-01,125.00
INV-02,abc
INV-03,375.50
INV-04,
INV-05,-40.00
INV-06,99.50
```
