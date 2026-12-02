"""Problem 5.5: Fixing a Circular Import — Solution A Package Root (Hard).

Problem:
    Expose the shared-types solution cleanly from ``bank`` with zero circular
    imports regardless of module import order.

Approach:
    1. Re-export ``Account``, ``Transaction``, ``create_account``,
       ``account_summary``, and ``transfer`` from their dedicated modules.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from .accounts import account_summary, create_account
from .transactions import transfer
from .types import Account, Transaction

__all__ = [
    "Account",
    "Transaction",
    "account_summary",
    "create_account",
    "transfer",
]
