# T03-P02: Department-wise Salary Revision

**Difficulty:** Easy

## Problem Overview

Human Resources has approved a 10% compensation revision specifically for employees in the Engineering department. Given a mapping of employees with department and current salary fields, generate a new dictionary containing revised whole-rupee salaries for eligible staff only.

## Approach

1. Model each employee profile with a `StaffRecord` `TypedDict`.
2. Validate non-negative raise rates and salaries before computation.
3. Use `decimal.Decimal` with `ROUND_HALF_UP` inside a dictionary comprehension to avoid binary floating-point drift while filtering to `dept == "Eng"`.

## Sample Input

```python
{
    "Nikhil": {"dept": "Eng", "salary": 92000},
    "Priya": {"dept": "Finance", "salary": 68000},
    "Kavita": {"dept": "Eng", "salary": 105000},
    "Suresh": {"dept": "HR", "salary": 54000},
    "Deepak": {"dept": "Eng", "salary": 84500},
}
```

## Sample Output

```python
{"Nikhil": 101200, "Kavita": 115500, "Deepak": 92950}
```

## Running the Module

```powershell
$env:PYTHONPATH = "src"
python -m salary_revision.revision
```

Or run directly:

```powershell
python src/salary_revision/revision.py
```
