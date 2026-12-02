"""Problem 7.2: Employee Directory Record — Package Root (Easy).

Problem:
    Re-export ``Employee`` cleanly from the ``employee`` package.

Approach:
    1. Import ``Employee`` from ``.employee`` and define ``__all__``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .employee import Employee

__all__ = ["Employee"]
