"""Problem 5.5: Fixing a Circular Import — Solution B Accounts Module (Hard).

Problem:
    Break the runtime import cycle between ``accounts`` and ``transactions``
    when the mutual reference is only needed for type hints.

Approach:
    1. Enable postponed evaluation of type annotations via
       ``from __future__ import annotations``.
    2. Guard the import of ``Transaction`` inside ``if TYPE_CHECKING:`` so it
       is visible to static type checkers (mypy/pyright) but skipped at
       runtime.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

# Skipped at runtime (TYPE_CHECKING is False), eliminating the import cycle.
if TYPE_CHECKING:
    from .transactions import Transaction


@dataclass
class Account:
    """Bank account holding its balance and a history of transactions."""

    account_id: str
    owner: str
    balance: float = 0.0
    history: list[Transaction] = field(default_factory=list)

    def add_transaction(self, entry: Transaction) -> None:
        """Append a completed transaction record to this account's history.

        Args:
            entry: Transaction instance to record.
        """
        self.history.append(entry)
