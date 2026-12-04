"""Event-Sourced Account package exports.

Problem:
    Expose typed event dataclasses, serialization helpers, replay function,
    and `UnknownEventError` at the package level.

Approach:
    Re-export all public symbols from `bank.events`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from bank.events import (
    AccountEvent,
    Deposited,
    UnknownEventError,
    Withdrawn,
    from_dict,
    replay,
    to_dict,
)

__all__ = [
    "AccountEvent",
    "Deposited",
    "Withdrawn",
    "UnknownEventError",
    "to_dict",
    "from_dict",
    "replay",
]
