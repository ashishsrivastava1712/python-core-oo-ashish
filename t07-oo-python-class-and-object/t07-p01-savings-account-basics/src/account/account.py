"""Problem 7.1: Savings Account Basics (Easy).

Problem:
    Model a basic bank savings account that tracks an owner and a balance,
    supports deposits and withdrawals, and protects against invalid
    (non-positive) transaction amounts and overdrafts.

Approach:
    1. Define ``Account`` with instance attributes ``owner`` and ``balance``.
    2. Validate in ``deposit(amount)`` that ``amount > 0`` before adding.
    3. Validate in ``withdraw(amount)`` that ``amount > 0`` and
       ``amount <= self.balance``; raise ``ValueError("Insufficient balance")``
       on overdraft.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations


class Account:
    """Simple savings account supporting validated deposits and withdrawals."""

    def __init__(self, owner: str, balance: int | float = 0) -> None:
        """Create a savings account for ``owner`` with an opening ``balance``.

        Args:
            owner: Full name of the account holder.
            balance: Initial deposit balance (must be non-negative).

        Raises:
            ValueError: If ``balance`` is negative.
        """
        # Opening balance cannot start below zero.
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.owner: str = owner
        self.balance: int | float = balance

    def deposit(self, amount: int | float) -> None:
        """Add a strictly positive ``amount`` to the account balance.

        Args:
            amount: Amount to deposit.

        Raises:
            ValueError: If ``amount`` is zero or negative.
        """
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount

    def withdraw(self, amount: int | float) -> None:
        """Deduct a strictly positive ``amount`` if sufficient funds exist.

        Args:
            amount: Amount to withdraw.

        Raises:
            ValueError: If ``amount`` is non-positive or exceeds balance.
        """
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        # Prevent overdrafts by checking balance before deducting.
        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount
