"""Problem 7.2: Employee Directory Record (Easy).

Problem:
    Model an employee directory record that provides both a friendly
    human-readable display format (``__str__``) and an unambiguous
    developer-facing representation (``__repr__``).

Approach:
    1. Store ``emp_id``, ``name``, ``dept``, and ``salary`` on ``Employee``.
    2. Implement ``__str__`` returning ``"<name> (<emp_id>) - <dept>"``.
    3. Implement ``__repr__`` returning a valid constructor-style string
       ``"Employee(emp_id=..., name=..., dept=..., salary=...)"``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations


class Employee:
    """Represents an employee record in a company directory."""

    def __init__(
        self,
        emp_id: int,
        name: str,
        dept: str,
        salary: int | float,
    ) -> None:
        """Initialize an employee directory record.

        Args:
            emp_id: Unique numeric employee ID.
            name: Employee's display name.
            dept: Department name.
            salary: Employee's salary (must be non-negative).

        Raises:
            ValueError: If ``salary`` is negative.
        """
        if salary < 0:
            raise ValueError("Salary cannot be negative")

        self.emp_id: int = emp_id
        self.name: str = name
        self.dept: str = dept
        self.salary: int | float = salary

    def __str__(self) -> str:
        """Return a concise, human-readable summary for end users.

        Returns:
            Formatted string such as ``"Asha (101) - Engineering"``.
        """
        return f"{self.name} ({self.emp_id}) - {self.dept}"

    def __repr__(self) -> str:
        """Return an unambiguous developer representation of the employee.

        Returns:
            Constructor-style string showing all attribute values.
        """
        return (
            f"Employee(emp_id={self.emp_id!r}, name={self.name!r}, "
            f"dept={self.dept!r}, salary={self.salary!r})"
        )
