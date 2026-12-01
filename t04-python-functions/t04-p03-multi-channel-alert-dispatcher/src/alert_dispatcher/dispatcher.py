"""Multi-Channel Alert Dispatcher (Topic 4.3 - Intermediate).

Problem:
    Build a notification dispatcher ``notify`` that uses ``*recipients`` to
    accept any number of target recipients, a keyword-only ``priority``
    parameter (defaulting to ``'normal'``), and ``**metadata`` to attach
    arbitrary extra key-value tags to every outgoing alert record.

Approach:
    1. Accept ``channel``, ``message``, ``*recipients``, ``priority='normal'``,
       and ``**metadata``.
    2. Use a list comprehension to construct one alert dictionary per
       recipient containing ``channel``, ``to``, ``msg``, ``priority``, and
       all unpacked ``**metadata`` fields.
    3. Return the list of alert dictionaries.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from typing import Any


def notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: Any,
) -> list[dict[str, Any]]:
    """Build alert payload dictionaries for each recipient on a channel.

    Args:
        channel: Delivery channel name (e.g., ``"sms"``, ``"email"``, ``"slack"``).
        message: Alert message text to send.
        *recipients: Variable number of recipient identifiers.
        priority: Keyword-only alert priority (default ``"normal"``).
        **metadata: Arbitrary extra key-value attributes attached to every alert.

    Returns:
        List of alert dictionaries, one per recipient.
    """
    # Build one independent dictionary per recipient and merge any extra metadata.
    return [
        {
            "channel": channel,
            "to": recipient,
            "msg": message,
            "priority": priority,
            **metadata,
        }
        for recipient in recipients
    ]


if __name__ == "__main__":
    alerts = notify(
        "sms",
        "Server down",
        "ops1",
        "ops2",
        priority="high",
        region="south",
    )
    print(alerts)
