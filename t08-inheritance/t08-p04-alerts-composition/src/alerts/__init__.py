"""Problem 8.4: Escaping Class Explosion — Package Root (Medium).

Problem:
    Expose the composition-based alert components cleanly from ``alerts``.

Approach:
    1. Re-export ``Alert``, channel classes, and priority classes from
       ``.composition``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .composition import (
    Alert,
    EmailChannel,
    Normal,
    SlackChannel,
    SmsChannel,
    Urgent,
)

__all__ = [
    "Alert",
    "EmailChannel",
    "Normal",
    "SlackChannel",
    "SmsChannel",
    "Urgent",
]
