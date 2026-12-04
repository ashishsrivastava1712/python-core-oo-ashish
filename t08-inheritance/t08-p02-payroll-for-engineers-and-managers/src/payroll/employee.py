"""Problem 8.2: Payroll for Engineers and Managers (Easy).

Problem:
    Calculate monthly payroll across employee roles where every employee
    receives a base salary, engineers earn an additional percentage bonus,
    and managers earn a team management allowance of 2000 per direct report.

Approach:
    1. Define base class ``Employee(name, base_salary)`` with
       ``monthly_pay()`` returning ``base_salary``.
    2. Define ``Engineer(name, base_salary, bonus_pct=0)`` calling
       ``super().monthly_pay()`` and adding ``base_salary * bonus_pct / 100``.
    3. Define ``Manager(name, base_salary, team_size=0)`` calling
       ``super().monthly_pay()`` and adding ``team_size * 2000``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations


class Employee:
    """Base employee with a fixed monthly base salary."""

    def __init__(self, name: str, base_salary: int | float) -> None:
        """Initialize an employee record.

        Args:
            name: Employee's full name.
            base_salary: Monthly base salary (must be non-negative).

        Raises:
            ValueError: If ``base_salary`` is negative.
        """
        if base_salary < 0:
            raise ValueError("base_salary cannot be negative")

        self.name: str = name
        self.base_salary: int | float = base_salary

    def monthly_pay(self) -> int | float:
        """Return the employee's monthly compensation."""
        return self.base_salary


class Engineer(Employee):
    """Engineer earning base salary plus a percentage performance bonus."""

    def __init__(
        self,
        name: str,
        base_salary: int | float,
        bonus_pct: int | float = 0,
    ) -> None:
        """Initialize an engineer with a base salary and bonus percentage.

        Args:
            name: Engineer's full name.
            base_salary: Monthly base salary.
            bonus_pct: Percentage bonus on top of base salary (default ``0``).

        Raises:
            ValueError: If ``bonus_pct`` is negative.
        """
        if bonus_pct < 0:
            raise ValueError("bonus_pct cannot be negative")

        super().__init__(name=name, base_salary=base_salary)
        self.bonus_pct: int | float = bonus_pct

    def monthly_pay(self) -> float:
        """Return base salary plus ``bonus_pct`` percent bonus."""
        # Build on the parent class calculation using super().
        return super().monthly_pay() + (self.base_salary * self.bonus_pct / 100)


class Manager(Employee):
    """Manager earning base salary plus 2000 per team member."""

    ALLOWANCE_PER_MEMBER: int = 2000

    def __init__(
        self,
        name: str,
        base_salary: int | float,
        team_size: int = 0,
    ) -> None:
        """Initialize a manager with a base salary and team size.

        Args:
            name: Manager's full name.
            base_salary: Monthly base salary.
            team_size: Number of direct reports (default ``0``).

        Raises:
            ValueError: If ``team_size`` is negative.
        """
        if team_size < 0:
            raise ValueError("team_size cannot be negative")

        super().__init__(name=name, base_salary=base_salary)
        self.team_size: int = team_size

    def monthly_pay(self) -> int | float:
        """Return base salary plus ``team_size * 2000`` management allowance."""
        return super().monthly_pay() + (self.team_size * self.ALLOWANCE_PER_MEMBER)
