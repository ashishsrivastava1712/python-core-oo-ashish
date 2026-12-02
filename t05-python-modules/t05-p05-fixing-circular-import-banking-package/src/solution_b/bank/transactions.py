"""Problem 5.5: Fixing a Circular Import — Solution B Transactions Module (Hard).

Problem:
    Define ``Transaction`` referencing ``Account`` for type checking without
    creating a runtime circular import.

Approach:
    1. Use ``from __future__ import annotations`` so ``Account`` annotations
       are stored as strings rather than evaluated immediately at import time.
    2. Import ``Account`` only under ``if TYPE_CHECKING:`` so runtime imports
       of ``accounts`` and ``transactions`` succeed in any order.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

# Skipped at runtime so transactions.py does not eagerly import accounts.py.
if TYPE_CHECKING:
    from .accounts import Account


@dataclass
class Transaction:
    """Represents a money transfer between two ``Account`` instances."""

    sender: Account
    receiver: Account
    amount: float

    def execute(self) -> None:
        """Apply the transfer to both accounts and record it in their history.

        Raises:
            ValueError: If ``amount`` is non-positive or ``sender`` lacks funds.
        """
        # Validate transfer amount and available balance.
        if self.amount <= 0:
            raise ValueError("Transfer amount must be positive")
        if self.amount > self.sender.balance:
            raise ValueError("Insufficient balance")

        # Update balances and append this transaction to both histories.
        self.sender.balance = round(self.sender.balance - self.amount, 2)
        self.receiver.balance = round(self.receiver.balance + self.amount, 2)
        self.sender.add_transaction(self)
        self.receiver.add_transaction(self)
