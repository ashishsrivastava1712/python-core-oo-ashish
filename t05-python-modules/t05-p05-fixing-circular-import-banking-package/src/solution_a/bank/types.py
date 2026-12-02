"""Problem 5.5: Fixing a Circular Import — Solution A Shared Types (Hard).

Problem:
    Eliminate the circular dependency between ``accounts`` and ``transactions``
    using the preferred architectural fix: extracting shared domain models into
    a dedicated ``types.py`` module.

Approach:
    1. Define the shared ``Account`` and ``Transaction`` data classes in
       ``bank.types`` with zero dependencies on sibling modules.
    2. Both ``bank.accounts`` and ``bank.transactions`` import one-way from
       ``bank.types``, making the dependency graph a clean DAG.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Transaction:
    """Immutable-style record describing a transfer between two accounts."""

    sender_id: str
    receiver_id: str
    amount: float


@dataclass
class Account:
    """Shared bank account model used by both accounts and transactions."""

    account_id: str
    owner: str
    balance: float = 0.0
    history: list[Transaction] = field(default_factory=list)

    def deposit(self, amount: float) -> None:
        """Add a positive ``amount`` to this account's balance.

        Args:
            amount: Positive amount to credit.

        Raises:
            ValueError: If ``amount`` is not positive.
        """
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance = round(self.balance + amount, 2)

    def withdraw(self, amount: float) -> None:
        """Deduct a positive ``amount`` from this account's balance.

        Args:
            amount: Positive amount to debit.

        Raises:
            ValueError: If ``amount`` is not positive or exceeds balance.
        """
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance = round(self.balance - amount, 2)
