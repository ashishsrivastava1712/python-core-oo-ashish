"""Problem 8.4: Escaping Class Explosion — Inheritance Approach (Medium).

Problem:
    Demonstrate why modeling two independent axes (delivery channel x alert
    priority) with subclassing causes a "class explosion": every new channel
    or priority multiplies the number of subclasses required.

Approach:
    1. Define a base ``Alert`` class, intermediate channel classes
       (``EmailAlert``, ``SmsAlert``), and concrete channel-priority
       combinations (``UrgentEmailAlert``, ``NormalEmailAlert``,
       ``UrgentSmsAlert``, ``NormalSmsAlert``) — 7 classes just for 2x2!

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations


class Alert:
    """Base alert class in the inheritance-based hierarchy."""

    channel_name: str = "ALERT"
    priority_label: str = "NORMAL"

    def send(self, message: str) -> str:
        """Format and return the alert dispatch string.

        Args:
            message: Alert body text.

        Returns:
            Formatted alert message string.
        """
        return f"{self.channel_name}[{self.priority_label}]: {message}"


class EmailAlert(Alert):
    """Alert delivered over email."""

    channel_name: str = "EMAIL"


class SmsAlert(Alert):
    """Alert delivered over SMS."""

    channel_name: str = "SMS"


class UrgentEmailAlert(EmailAlert):
    """High-priority alert sent via email."""

    priority_label: str = "URGENT"


class NormalEmailAlert(EmailAlert):
    """Normal-priority alert sent via email."""

    priority_label: str = "NORMAL"


class UrgentSmsAlert(SmsAlert):
    """High-priority alert sent via SMS."""

    priority_label: str = "URGENT"


class NormalSmsAlert(SmsAlert):
    """Normal-priority alert sent via SMS."""

    priority_label: str = "NORMAL"
