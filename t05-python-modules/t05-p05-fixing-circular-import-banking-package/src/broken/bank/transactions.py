"""Problem 5.5: Fixing a Circular Import — Broken Transactions Module (Hard).

Problem:
    Pair with ``broken.bank.accounts`` to reproduce the circular import error
    when either module is imported first.

Approach:
    1. Import ``Account`` from ``.accounts`` at the top of the file.
    2. Because ``.accounts`` already imported ``.transactions``, ``Account``
       is not yet bound, triggering ``ImportError``.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

# BUG: Importing Account here while accounts.py is still executing creates
# an import cycle (accounts -> transactions -> accounts).
from .accounts import Account


class Transaction:
    """Represents a money transfer between two bank accounts."""

    def __init__(self, sender: Account, receiver: Account, amount: float) -> None:
        """Initialize a transfer between ``sender`` and ``receiver``.

        Args:
            sender: Source account to debit.
            receiver: Destination account to credit.
            amount: Transfer amount.
        """
        self.sender = sender
        self.receiver = receiver
        self.amount = amount

    def execute(self) -> None:
        """Transfer ``amount`` from ``sender`` to ``receiver``."""
        self.sender.balance -= self.amount
        self.receiver.balance += self.amount
        self.sender.add_transaction(self)
        self.receiver.add_transaction(self)
