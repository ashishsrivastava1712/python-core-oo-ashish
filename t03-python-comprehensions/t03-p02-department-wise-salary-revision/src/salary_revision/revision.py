"""Department-wise Salary Revision.

Applies a configurable percentage raise exclusively to employees in a target
department (defaulting to a 10% raise for Engineering) using a dictionary
comprehension and exact decimal rounding to whole currency units.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from collections.abc import Mapping
from decimal import Decimal, ROUND_HALF_UP
from typing import TypedDict


class StaffRecord(TypedDict):
    """Typed employee profile storing department code and base salary."""

    dept: str
    salary: int


def _apply_raise_whole_rupees(base_salary: int, raise_rate: Decimal) -> int:
    """Compute a revised salary rounded half-up to the nearest whole rupee."""
    multiplier = Decimal("1") + raise_rate
    adjusted = (Decimal(base_salary) * multiplier).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP
    )
    return int(adjusted)


def compute_revised_payroll(
    roster: Mapping[str, StaffRecord],
    target_dept: str = "Eng",
    raise_rate: Decimal | str | float = Decimal("0.10"),
) -> dict[str, int]:
    """Build a mapping of revised salaries for employees in the target department.

    Args:
        roster: Mapping of employee name to department and current salary record.
        target_dept: Department code eligible for the revision (default ``"Eng"``).
        raise_rate: Fractional increase to apply (default ``0.10`` for 10%).

    Returns:
        A dictionary mapping eligible employee names to revised integer salaries.

    Raises:
        ValueError: If ``raise_rate`` is negative or any employee salary is negative.
    """
    # Normalize the raise rate into Decimal for exact currency arithmetic
    normalized_rate = (
        raise_rate if isinstance(raise_rate, Decimal) else Decimal(str(raise_rate))
    )
    if normalized_rate < Decimal("0"):
        raise ValueError(f"Raise rate cannot be negative: {normalized_rate}")

    # Validate salary figures across the input roster
    for staff_name, profile in roster.items():
        if profile["salary"] < 0:
            raise ValueError(
                f"Salary cannot be negative for '{staff_name}': {profile['salary']}"
            )

    # Filter to the target department and calculate revised whole-rupee salaries
    return {
        staff_name: _apply_raise_whole_rupees(profile["salary"], normalized_rate)
        for staff_name, profile in roster.items()
        if profile["dept"] == target_dept
    }


def run_demo() -> None:
    """Run a demonstration of department-filtered salary revision."""
    company_roster: dict[str, StaffRecord] = {
        "Nikhil": {"dept": "Eng", "salary": 92000},
        "Priya": {"dept": "Finance", "salary": 68000},
        "Kavita": {"dept": "Eng", "salary": 105000},
        "Suresh": {"dept": "HR", "salary": 54000},
        "Deepak": {"dept": "Eng", "salary": 84500},
    }

    revised = compute_revised_payroll(company_roster)
    print(f"Eligible Engineering revisions (+10%): {revised}")


if __name__ == "__main__":
    run_demo()
