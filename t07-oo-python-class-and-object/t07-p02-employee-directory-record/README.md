# P02 - Employee Directory Record

## Problem Overview

Design an `Employee` class that stores key directory details (`emp_id`, `name`, `dept`, `salary`) and cleanly distinguishes between a user-facing summary (`__str__`) and an unambiguous debugging representation (`__repr__`).

## Package Layout

```text
t07-p02-employee-directory-record/
├── main.py
├── pyproject.toml
├── requirements.txt
├── README.md
└── src/
    └── employee/
        ├── __init__.py
        └── employee.py
```

## Design and Behavior

- Validates that `emp_id` is positive, `name` and `dept` are non-empty strings, and `salary` is non-negative.
- `__str__()` produces a compact display line (`Name (ID) - Department`) appropriate for directory listings and UI output.
- `__repr__()` produces a full constructor-like string showing all field names and values for logs and debugging sessions.

## Usage

Run the interactive program:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Run the module demo directly:

```powershell
$env:PYTHONPATH = "src"
python -m employee.employee
```

## Sample Run

```text
Enter employee ID: 204
Enter employee name: Rohan Kulkarni
Enter department: Platform Engineering
Enter salary: 92000

Rohan Kulkarni (204) - Platform Engineering
Employee(emp_id=204, name='Rohan Kulkarni', dept='Platform Engineering', salary=92000.0)
```
