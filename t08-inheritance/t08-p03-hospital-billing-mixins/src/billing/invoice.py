"""Problem 8.3: Audit, Timestamp and Soft-Delete Mixins — Invoice Model (Medium).

Problem:
    Compose ``AuditMixin``, ``TimestampMixin``, ``SoftDeleteMixin``, and
    ``Base`` into a hospital billing ``Invoice`` model whose ``save()`` call
    flows predictably through each mixin in C3 MRO order.

Approach:
    1. Define ``class Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base)``
       so mixins appear left-to-right before ``Base``.
    2. Initialize ``invoice_id`` and ``amount`` while calling
       ``super().__init__()`` to initialize every mixin and ``Base``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .base import Base
from .mixins import AuditMixin, SoftDeleteMixin, TimestampMixin


class Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base):
    """Hospital billing invoice enhanced with audit, timestamp, and soft-delete."""

    def __init__(self, invoice_id: str, amount: int | float) -> None:
        """Initialize a hospital invoice and all cooperative parent mixins.

        Args:
            invoice_id: Unique invoice identifier.
            amount: Total billed amount (must be non-negative).

        Raises:
            ValueError: If ``amount`` is negative.
        """
        if amount < 0:
            raise ValueError("Invoice amount cannot be negative")

        # Cooperative super().__init__() initializes every mixin and Base.
        super().__init__()
        self.invoice_id: str = invoice_id
        self.amount: int | float = amount
