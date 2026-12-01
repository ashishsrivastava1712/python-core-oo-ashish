"""Department-wise Salary Revision (Topic 3.2 - Easy).

Problem:
    Given an employee dictionary mapping employee names to
    ``{"dept": ..., "salary": ...}``, produce a new dictionary containing
    only Engineering (``"Eng"``) employees with a 10% salary raise applied
    (rounded to the nearest whole number) using a dictionary comprehension.

Approach:
    1. Iterate over ``employees.items()`` inside a dict comprehension.
    2. Filter to employees whose ``dept`` matches the target department
       (default ``"Eng"``).
    3. Compute the revised salary with ``round(info["salary"] * multiplier)``.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from typing import Any


def revise_engineering_salaries(
    employees: dict[str, dict[str, Any]],
    department: str = "Eng",
    raise_pct: float = 10.0,
) -> dict[str, int]:
    """Apply a percentage salary raise to employees in a given department.

    Args:
        employees: Mapping of employee name to ``{"dept": str, "salary": int}``.
        department: Department eligible for the raise (default ``"Eng"``).
        raise_pct: Percentage increase to apply (default ``10.0`` for 10%).

    Returns:
        Dictionary mapping eligible employee names to their revised integer
        salaries.
    """
    multiplier = 1 + (raise_pct / 100)

    # Filter to the target department and calculate revised salaries in one step.
    return {
        name: round(info["salary"] * multiplier)
        for name, info in employees.items()
        if info["dept"] == department
    }


if __name__ == "__main__":
    sample_employees: dict[str, dict[str, Any]] = {
        "Asha": {"dept": "Eng", "salary": 80000},
        "Ravi": {"dept": "HR", "salary": 60000},
        "Meena": {"dept": "Eng", "salary": 90000},
    }
    print(revise_engineering_salaries(sample_employees))
