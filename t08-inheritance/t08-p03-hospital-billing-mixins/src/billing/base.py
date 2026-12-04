"""Problem 8.3: Audit, Timestamp and Soft-Delete Mixins — Base Class (Medium).

Problem:
    Provide the terminal ``Base`` persistence class at the end of a
    cooperative multiple-inheritance chain so mixins can safely call
    ``super().save()`` in Python's C3 Method Resolution Order (MRO).

Approach:
    1. Initialize an execution trace list ``self.log`` inside ``Base.__init__``.
    2. Implement ``save()`` to append ``'base:persisted'`` and return the
       completed trace list.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations


class Base:
    """Base persistence model at the end of the cooperative mixin chain."""

    def __init__(self) -> None:
        """Initialize the shared lifecycle log used during ``save()``."""
        self.log: list[str] = []

    def save(self) -> list[str]:
        """Persist the record and return the ordered lifecycle event log.

        Returns:
            List of lifecycle step markers recorded along the MRO chain.
        """
        # Terminal persistence step; does not call super().save() because
        # object has no save() method.
        self.log.append("base:persisted")
        return self.log
