"""Problem 5.5: Fixing a Circular Import — Solution B Package Root (Hard).

Problem:
    Expose ``Account`` and ``Transaction`` cleanly from ``bank`` using the
    ``TYPE_CHECKING`` pattern.

Approach:
    1. Re-export ``Account`` from ``.accounts`` and ``Transaction`` from
       ``.transactions`` cleanly with no runtime circular dependency.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from .accounts import Account
from .transactions import Transaction

__all__ = ["Account", "Transaction"]
