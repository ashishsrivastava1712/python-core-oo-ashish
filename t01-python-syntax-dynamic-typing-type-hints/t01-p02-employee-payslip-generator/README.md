# P02 - Employee Payslip Generator

## Problem Overview

Generate a formatted monthly employee payslip given the employee's name, basic salary, HRA percentage, and PF deduction percentage.

## Calculation Rules

- `HRA = Basic Salary * (HRA Percentage / 100)`
- `Gross Salary = Basic Salary + HRA`
- `PF = Basic Salary * (PF Percentage / 100)` (computed strictly on basic salary)
- `Net Pay = Gross Salary - PF`

All currency values are computed with `decimal.Decimal` and quantized to two decimal places using `ROUND_HALF_UP`.

## Approach

- `build_payslip` validates the employee name and numeric bounds before returning a frozen `PayslipSummary` dataclass.
- `render_payslip` formats each line item into an aligned payslip summary.
- `run_payslip_cli` provides an interactive terminal interface with clear input validation messages.

## Package Structure

```text
t01-p02-employee-payslip-generator/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── employee_payslip/
        ├── __init__.py
        └── payslip.py
```

## Usage

Run interactively from the Topic 1 directory:

```powershell
python t01-p02-employee-payslip-generator/src/employee_payslip/payslip.py
```

Or invoke directly from Python:

```python
from decimal import Decimal
from employee_payslip import build_payslip, render_payslip

summary = build_payslip("Priya Nair", Decimal("65000"), Decimal("35"), Decimal("12"))
print(render_payslip(summary))
```

## Sample Run

Input:

```text
Employee name: Priya Nair
Basic salary: 65000
HRA percentage: 35
PF percentage: 12
```

Output:

```text
Employee : Priya Nair
Basic    : 65000.00
HRA      : 22750.00
Gross    : 87750.00
PF       : 7800.00
Net pay  : 79950.00
```

## Quality Checks

```powershell
ruff check t01-p02-employee-payslip-generator/src
black --check t01-p02-employee-payslip-generator/src
mypy t01-p02-employee-payslip-generator/src
```
