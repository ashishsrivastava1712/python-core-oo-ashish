"""Problem 7.1: Savings Account Basics — Package Root (Easy).

Problem:
    Re-export ``Account`` from the ``account`` package.

Approach:
    1. Import ``Account`` from ``.account`` and declare ``__all__``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .account import Account

__all__ = ["Account"]
