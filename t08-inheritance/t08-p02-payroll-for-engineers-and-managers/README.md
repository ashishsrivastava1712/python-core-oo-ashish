# P02 - Payroll for Engineers and Managers

## Overview

This package demonstrates inheritance and method extension via `super()` for monthly payroll computation. Shared employee validation and base pay behavior live in `Employee`, while `Engineer` and `Manager` layer role-specific incentives on top.

## Package Layout

```text
t08-p02-payroll-for-engineers-and-managers/
|-- src/
|   `-- payroll/
|       |-- __init__.py
|       `-- employee.py
|-- main.py
|-- pyproject.toml
|-- requirements.txt
`-- README.md
```

## Class Hierarchy

- `Employee`: Stores employee `name` and `base_salary` and returns `base_salary` from `monthly_pay()`.
- `Engineer(Employee)`: Adds `bonus_percent` and extends `monthly_pay()` by adding `base_salary * (bonus_percent / 100)`.
- `Manager(Employee)`: Adds `team_size` and extends `monthly_pay()` by adding Rs. 2,000 per direct report.

## Sample Output

With `Engineer("Rohan Verma", 90000, 12)` and `Manager("Meera Nair", 115000, 6)`:

```text
Engineer Rohan Verma: Rs. 100,800.00
Manager Meera Nair: Rs. 127,000.00
```

## Running the Program

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py --demo
```
