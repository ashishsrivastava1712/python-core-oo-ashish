"""Problem 8.2: Payroll for Engineers and Managers — Package Root (Easy).

Problem:
    Re-export ``Employee``, ``Engineer``, and ``Manager`` from ``payroll``.

Approach:
    1. Import ``Employee``, ``Engineer``, and ``Manager`` from ``.employee``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .employee import Employee, Engineer, Manager

__all__ = ["Employee", "Engineer", "Manager"]
