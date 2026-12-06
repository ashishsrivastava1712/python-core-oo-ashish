# T11-P04: Bulk Customer Import with ExceptionGroup

## Problem Statement

Validate a batch of incoming customer records in a single pass without stopping
at the first bad record, preserve all valid customer IDs, and report multiple
heterogeneous validation errors grouped by exception type.

## Approach

- Inspect every customer dictionary for required fields (`id`, `age`), strict
  integer typing (excluding `bool`), and valid age bounds (`0..150`).
- Append valid customer IDs into a caller-provided list so partial import
  progress survives when errors are raised.
- Collect all `KeyError` and `ValueError` instances and raise them together via
  Python 3.11+ `ExceptionGroup`.
- Separate error categories at the call site using `except* ValueError` and
  `except* KeyError`.

## Project Layout

```text
t11-p04-bulk-customer-import/
├── src/
│   └── customer_import/
│       ├── __init__.py
│       └── processor.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Usage

Requires Python 3.11 or newer:

```powershell
$env:PYTHONPATH = "src"
py -3.11 main.py
```

### Sample Output

```text
Successfully imported IDs : [1001, 1005]
ValueError group (2)      : ["customer 1002: 'age' must be between 0 and 150 (got -12)", "customer 1004: 'age' must be an int (got 'unknown')"]
KeyError group (2)        : ["customer 1003: missing 'age' field", "row 6: missing required 'id' field"]
```
