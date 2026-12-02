"""Problem 5.5: Fixing a Circular Import — Solution A Transactions Module (Hard).

Problem:
    Execute transfers between accounts cleanly without importing
    ``bank.accounts``.

Approach:
    1. Import ``Account`` and ``Transaction`` one-way from ``.types``.
    2. Provide ``transfer(sender, receiver, amount)`` which validates funds,
       updates both balances, records the ``Transaction`` on both accounts,
       and returns the created ``Transaction``.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

# One-way import from .types keeps accounts and transactions decoupled.
from .types import Account, Transaction


def transfer(sender: Account, receiver: Account, amount: float) -> Transaction:
    """Transfer ``amount`` from ``sender`` to ``receiver`` and log the entry.

    Args:
        sender: Source account to debit.
        receiver: Destination account to credit.
        amount: Positive amount to transfer.

    Returns:
        The recorded ``Transaction`` object.

    Raises:
        ValueError: If ``amount`` is non-positive or ``sender`` lacks funds.
    """
    # Step 1: Debit sender first (this validates amount > 0 and balance >= amount).
    sender.withdraw(amount)

    # Step 2: Credit receiver with the transferred amount.
    receiver.deposit(amount)

    # Step 3: Record the transfer on both accounts' histories.
    entry = Transaction(
        sender_id=sender.account_id,
        receiver_id=receiver.account_id,
        amount=amount,
    )
    sender.history.append(entry)
    receiver.history.append(entry)
    return entry


__all__ = ["Account", "Transaction", "transfer"]
