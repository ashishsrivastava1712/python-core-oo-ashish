"""Problem 10.5: Event-Sourced Account with Typed Events — Event Store (Hard).

Problem:
    An event-sourced bank account stores immutable, memory-efficient domain
    events (`Deposited`, `Withdrawn`) instead of overwriting a mutable
    balance. Events must serialize cleanly to dicts with a `'type'` tag,
    deserialize back into typed event objects (raising `UnknownEventError`
    on unrecognized types), and replay to compute the current balance.

Approach:
    1. Define `Deposited` and `Withdrawn` using
       `@dataclass(frozen=True, slots=True, kw_only=True)` for immutability,
       low memory overhead, and explicit keyword construction.
    2. Define `UnknownEventError(ValueError)` for unknown event tags.
    3. Implement `to_dict(event)` with `dataclasses.asdict` plus a `'type'`
       field, and `from_dict(data)` using a simple event-type lookup map.
    4. Implement `replay(events)` using `match/case` to fold deposits and
       withdrawals into the final account balance.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


class UnknownEventError(ValueError):
    """Raised when `from_dict` encounters an unsupported event `'type'`."""


@dataclass(frozen=True, slots=True, kw_only=True)
class Deposited:
    """Immutable event recording a positive deposit into an account."""

    account_id: str
    amount: int

    def __post_init__(self) -> None:
        """Ensure deposited amount is strictly positive."""
        if self.amount <= 0:
            raise ValueError("Deposit amount must be positive.")


@dataclass(frozen=True, slots=True, kw_only=True)
class Withdrawn:
    """Immutable event recording a positive withdrawal from an account."""

    account_id: str
    amount: int

    def __post_init__(self) -> None:
        """Ensure withdrawn amount is strictly positive."""
        if self.amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")


# Type alias representing any supported account event.
AccountEvent = Deposited | Withdrawn

# Lookup map used by `from_dict` to reconstruct typed event instances.
_EVENT_TYPES: dict[str, type[Deposited] | type[Withdrawn]] = {
    "Deposited": Deposited,
    "Withdrawn": Withdrawn,
}


def to_dict(event: AccountEvent) -> dict[str, Any]:
    """Serialize a typed account event into a tagged dictionary.

    Args:
        event: A `Deposited` or `Withdrawn` event instance.

    Returns:
        Dictionary with `'type'` first, followed by the event's fields.
    """
    return {"type": type(event).__name__, **asdict(event)}


def from_dict(data: dict[str, Any]) -> AccountEvent:
    """Deserialize a tagged event dictionary back into a typed event.

    Args:
        data: Dictionary containing `'type'`, `'account_id'`, and `'amount'`.

    Returns:
        Reconstructed `Deposited` or `Withdrawn` dataclass instance.

    Raises:
        UnknownEventError: If `'type'` is missing or not recognized.
    """
    event_type = data.get("type")
    event_cls = _EVENT_TYPES.get(str(event_type))
    if event_cls is None:
        raise UnknownEventError(f"Unknown event type: {event_type!r}")

    # Pass all fields except the `'type'` tag as keyword arguments.
    payload = {key: value for key, value in data.items() if key != "type"}
    return event_cls(**payload)


def replay(events: list[AccountEvent]) -> int:
    """Replay a stream of account events to compute the final balance.

    Args:
        events: Ordered list of `Deposited` and `Withdrawn` events.

    Returns:
        Resulting integer balance after applying all events in order.
    """
    balance = 0
    for event in events:
        # Pattern match on the typed event class to update the running balance.
        match event:
            case Deposited(amount=amount):
                balance += amount
            case Withdrawn(amount=amount):
                balance -= amount
            case _:
                raise UnknownEventError(
                    f"Unsupported event instance: {type(event).__name__}"
                )
    return balance
