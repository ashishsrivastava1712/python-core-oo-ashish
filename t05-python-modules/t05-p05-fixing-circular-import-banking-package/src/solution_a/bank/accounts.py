"""Problem 5.5: Fixing a Circular Import — Solution A Accounts Module (Hard).

Problem:
    Provide account creation and summary helpers without importing
    ``bank.transactions``.

Approach:
    1. Import ``Account`` and ``Transaction`` one-way from ``.types``.
    2. Implement simple helper functions ``create_account`` and
       ``account_summary``.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

# One-way import from .types breaks the cycle completely.
from .types import Account, Transaction


def create_account(account_id: str, owner: str, balance: float = 0.0) -> Account:
    """Create and return a new ``Account`` instance.

    Args:
        account_id: Unique identifier for the account.
        owner: Account holder's full name.
        balance: Opening balance (must be non-negative).

    Returns:
        Newly initialized ``Account``.

    Raises:
        ValueError: If ``balance`` is negative.
    """
    if balance < 0:
        raise ValueError("Opening balance cannot be negative")
    return Account(account_id=account_id, owner=owner, balance=balance)


def account_summary(account: Account) -> str:
    """Return a human-readable summary of an account's state.

    Args:
        account: Account instance to summarize.

    Returns:
        Formatted summary string including balance and transaction count.
    """
    return (
        f"{account.owner} ({account.account_id}): "
        f"balance={account.balance:.2f}, transactions={len(account.history)}"
    )


__all__ = ["Account", "Transaction", "account_summary", "create_account"]
