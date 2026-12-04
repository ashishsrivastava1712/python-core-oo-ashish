"""Problem 8.3: Audit, Timestamp and Soft-Delete Mixins — Mixins Module (Medium).

Problem:
    Provide three small, focused, cooperative mixins — ``AuditMixin``,
    ``TimestampMixin``, and ``SoftDeleteMixin`` — that hook into ``save()``
    and delegate cleanly to the next class in the MRO using ``super()``.

Approach:
    1. ``AuditMixin.save()`` logs ``'audit:begin'`` and calls ``super().save()``.
    2. ``TimestampMixin.save()`` sets ``updated_at``, logs ``'timestamp:set'``,
       and calls ``super().save()``.
    3. ``SoftDeleteMixin`` adds ``soft_delete()`` and checks ``self.deleted``
       inside ``save()`` before logging ``'softdelete:check'`` and calling
       ``super().save()``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from datetime import datetime, timezone


class AuditMixin:
    """Mixin that logs the start of an audit trail whenever ``save()`` runs."""

    log: list[str]

    def save(self) -> list[str]:
        """Record the audit marker and forward ``save()`` along the MRO."""
        self.log.append("audit:begin")
        return super().save()  # type: ignore[misc]


class TimestampMixin:
    """Mixin that stamps ``updated_at`` in UTC whenever ``save()`` runs."""

    log: list[str]

    def __init__(self) -> None:
        """Initialize ``updated_at`` and cooperatively call ``super().__init__``."""
        self.updated_at: datetime | None = None
        super().__init__()

    def save(self) -> list[str]:
        """Update the UTC timestamp, record the step, and call ``super().save()``."""
        self.updated_at = datetime.now(timezone.utc)
        self.log.append("timestamp:set")
        return super().save()  # type: ignore[misc]


class SoftDeleteMixin:
    """Mixin that supports soft deletion and blocks saving deleted records."""

    log: list[str]

    def __init__(self) -> None:
        """Initialize ``deleted`` flag and cooperatively call ``super().__init__``."""
        self.deleted: bool = False
        super().__init__()

    def soft_delete(self) -> None:
        """Mark this record as soft-deleted without physically removing it."""
        self.deleted = True

    def save(self) -> list[str]:
        """Verify the record is not soft-deleted, log the check, and continue.

        Raises:
            ValueError: If the record has already been soft-deleted.
        """
        if self.deleted:
            raise ValueError("Cannot save a soft-deleted record")

        self.log.append("softdelete:check")
        return super().save()  # type: ignore[misc]
