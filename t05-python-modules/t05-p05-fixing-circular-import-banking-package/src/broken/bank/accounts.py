"""Problem 5.5: Fixing a Circular Import — Broken Accounts Module (Hard).

Problem:
    Demonstrate why eager top-level mutual imports between ``accounts`` and
    ``transactions`` fail with an ``ImportError`` at import time.

Approach:
    1. Import ``Transaction`` from ``.transactions`` at the top of the file.
    2. Because ``.transactions`` simultaneously imports ``Account`` from
       ``.accounts`` before ``Account`` is defined, Python raises an
       ``ImportError`` (circular import).

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

# BUG: Eagerly importing Transaction starts loading transactions.py before
# class Account is defined below, causing a circular ImportError.
from .transactions import Transaction


class Account:
    """Bank account holding a balance and a list of transactions."""

    def __init__(self, account_id: str, owner: str, balance: float = 0.0) -> None:
        """Initialize an account with an ID, owner name, and opening balance.

        Args:
            account_id: Unique account identifier.
            owner: Name of the account holder.
            balance: Initial account balance (default ``0.0``).
        """
        self.account_id = account_id
        self.owner = owner
        self.balance = balance
        self.history: list[Transaction] = []

    def add_transaction(self, entry: Transaction) -> None:
        """Append a transaction record to the account history.

        Args:
            entry: Transaction object associated with this account.
        """
        self.history.append(entry)
