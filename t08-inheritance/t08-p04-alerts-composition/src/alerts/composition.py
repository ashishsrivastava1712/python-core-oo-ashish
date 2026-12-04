"""Problem 8.4: Escaping Class Explosion — Composition Approach (Medium).

Problem:
    Replace the multiplicative subclass hierarchy with object composition so
    channels (Email, SMS, Slack) and priorities (Urgent, Normal) vary
    independently and can be combined freely at runtime.

Approach:
    1. Define small channel classes ``EmailChannel``, ``SmsChannel``, and
       ``SlackChannel`` that each expose a ``deliver(formatted_text)`` method.
    2. Define small priority classes ``Urgent`` and ``Normal`` that each
       expose a ``format(message)`` method.
    3. Define ``Alert(channel, priority)`` which composes a channel object
       and a priority object, delegating formatting and delivery inside
       ``send(message)``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from typing import Protocol


class Channel(Protocol):
    """Structural interface implemented by all delivery channels."""

    def deliver(self, payload: str) -> str:
        """Deliver a formatted alert payload over this channel."""


class Priority(Protocol):
    """Structural interface implemented by all priority levels."""

    def format(self, message: str) -> str:
        """Tag a raw alert message with this priority label."""


class EmailChannel:
    """Delivers alerts over the EMAIL channel."""

    def deliver(self, payload: str) -> str:
        """Prefix the formatted payload with ``EMAIL``."""
        return f"EMAIL{payload}"


class SmsChannel:
    """Delivers alerts over the SMS channel."""

    def deliver(self, payload: str) -> str:
        """Prefix the formatted payload with ``SMS``."""
        return f"SMS{payload}"


class SlackChannel:
    """Delivers alerts over the SLACK channel."""

    def deliver(self, payload: str) -> str:
        """Prefix the formatted payload with ``SLACK``."""
        return f"SLACK{payload}"


class Urgent:
    """Formats alert messages with the ``URGENT`` priority tag."""

    def format(self, message: str) -> str:
        """Return ``'[URGENT]: <message>'``."""
        return f"[URGENT]: {message}"


class Normal:
    """Formats alert messages with the ``NORMAL`` priority tag."""

    def format(self, message: str) -> str:
        """Return ``'[NORMAL]: <message>'``."""
        return f"[NORMAL]: {message}"


class Alert:
    """Alert composed from an independent delivery channel and priority."""

    def __init__(self, channel: Channel, priority: Priority) -> None:
        """Bind a delivery ``channel`` and a ``priority`` formatter.

        Args:
            channel: Object implementing ``deliver(payload) -> str``.
            priority: Object implementing ``format(message) -> str``.
        """
        self.channel: Channel = channel
        self.priority: Priority = priority

    def send(self, message: str) -> str:
        """Format ``message`` using priority and dispatch through channel.

        Args:
            message: Raw alert message text.

        Returns:
            Final delivered alert string (e.g., ``'SMS[URGENT]: Disk full'``).
        """
        # Step 1: Apply priority tagging.
        tagged = self.priority.format(message)
        # Step 2: Deliver through the chosen channel.
        return self.channel.deliver(tagged)
