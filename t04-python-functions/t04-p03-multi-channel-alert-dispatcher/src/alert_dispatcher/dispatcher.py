"""Multi-Channel Alert Dispatcher.

Builds structured notification records for an arbitrary number of on-call
recipients across channels such as SMS, email, or chat. Demonstrates combining
positional parameters, variable-length positional arguments (`*recipients`),
keyword-only parameters (`priority`), and variable-length keyword arguments
(`**metadata`) with deep-copied per-recipient metadata isolation.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

import copy
from pprint import pprint
from typing import Any

# Core payload fields reserved by the dispatcher envelope.
_RESERVED_KEYS: frozenset[str] = frozenset({"channel", "to", "msg", "priority"})


def _require_non_empty(value: str, field_name: str) -> str:
    """Trim whitespace and reject blank string fields."""
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"'{field_name}' must be a non-empty string.")
    return cleaned


def _build_record(
    channel: str,
    recipient: str,
    message: str,
    priority: str,
    metadata: dict[str, Any],
) -> dict[str, Any]:
    """Assemble an isolated dispatch dictionary for a single recipient."""
    record: dict[str, Any] = {
        "channel": channel,
        "to": recipient,
        "msg": message,
        "priority": priority,
    }
    # Deep-copy metadata so mutating one record never affects sibling records.
    for key, val in metadata.items():
        record[key] = copy.deepcopy(val)
    return record


def notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: Any,
) -> list[dict[str, Any]]:
    """Create one alert dispatch record per recipient with copied metadata.

    Args:
        channel: Delivery channel identifier (for example ``"sms"``, ``"slack"``).
        message: Human-readable alert body to deliver.
        *recipients: Zero or more target recipient identifiers.
        priority: Keyword-only urgency label. Defaults to ``"normal"``.
        **metadata: Arbitrary extra key-value fields copied into every record.

    Returns:
        List of dispatch dictionaries, one for each supplied recipient.

    Raises:
        ValueError: If ``channel``, ``message``, ``priority``, or any recipient
            is blank, or if ``metadata`` attempts to override a core envelope key.
    """
    clean_channel = _require_non_empty(channel, "channel")
    clean_message = _require_non_empty(message, "message")
    clean_priority = _require_non_empty(priority, "priority")

    # Guard against accidental collision with core envelope keys.
    conflicts = _RESERVED_KEYS.intersection(metadata)
    if conflicts:
        conflict_list = ", ".join(sorted(conflicts))
        raise ValueError(
            f"Metadata cannot override reserved dispatch fields: {conflict_list}."
        )

    # Build one isolated payload per validated recipient.
    dispatches: list[dict[str, Any]] = []
    for target in recipients:
        clean_recipient = _require_non_empty(target, "recipient")
        dispatches.append(
            _build_record(
                channel=clean_channel,
                recipient=clean_recipient,
                message=clean_message,
                priority=clean_priority,
                metadata=metadata,
            )
        )
    return dispatches


def main() -> None:
    """Demonstrate dispatching alerts across channels with extra metadata."""
    sms_batch = notify(
        "sms",
        "Primary database failover triggered",
        "oncall-west-1",
        "oncall-west-2",
        priority="high",
        region="ap-south-1",
        incident_id="INC-4821",
    )
    print("SMS Alert Batch:")
    pprint(sms_batch, sort_dicts=False)

    email_batch = notify(
        "email",
        "Nightly backup completed",
        "sre-digest@example.com",
        service="ledger-db",
    )
    print("\nEmail Alert Batch:")
    pprint(email_batch, sort_dicts=False)


if __name__ == "__main__":
    main()
