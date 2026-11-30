"""Webhook Payload Validator Using Type Hints.

Validates incoming payment webhook dictionaries at runtime by introspecting a
TypedDict schema with get_type_hints, get_origin, and get_args. Collects every
missing required key and type mismatch into a list of human-readable error
messages rather than stopping at the first failure.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

import types
from collections.abc import Mapping
from typing import Any, Literal, TypeAlias, TypedDict, Union, get_args, get_origin, get_type_hints

CurrencyCode: TypeAlias = Literal["INR", "USD", "EUR", "GBP"]


class _RequiredPaymentFields(TypedDict):
    """Required fields present in every valid payment webhook event."""

    event_id: str
    amount: int | float
    currency: CurrencyCode


class PaymentEvent(_RequiredPaymentFields, total=False):
    """Schema describing an incoming payment webhook payload."""

    metadata: dict[str, Any] | None


def _unwrap_qualifier(hint: Any) -> Any:
    """Strip Required/NotRequired wrappers when present on Python 3.11+ schemas."""
    origin = get_origin(hint)
    origin_name = getattr(origin, "_name", None) or getattr(origin, "__name__", None)
    if origin_name in {"Required", "NotRequired"}:
        inner_args = get_args(hint)
        return inner_args[0] if inner_args else Any
    return hint


def check_value_against_hint(value: object, expected_hint: Any) -> bool:
    """Verify whether a runtime value satisfies a Python typing annotation.

    Supports Any, NoneType, primitive types (strictly distinguishing bool from
    int/float), Literal, Union / PEP 604 unions, dict[K, V], and list[T].

    Args:
        value: Runtime object extracted from a payload.
        expected_hint: Resolved type annotation from get_type_hints.

    Returns:
        True when the value conforms to expected_hint; False otherwise.
    """
    unwrapped = _unwrap_qualifier(expected_hint)

    if unwrapped is Any:
        return True

    if unwrapped is type(None) or unwrapped is None:
        return value is None

    origin = get_origin(unwrapped)
    args = get_args(unwrapped)

    # Handle Union[A, B] as well as PEP 604 A | B syntax.
    if origin in (Union, types.UnionType):
        return any(check_value_against_hint(value, branch) for branch in args)

    # Handle Literal[...] by checking exact equality and avoiding bool/int conflation.
    if origin is Literal:
        return any(
            type(value) is type(allowed) and value == allowed for allowed in args
        )

    # Handle parameterized dictionaries such as dict[str, Any] or dict[str, str].
    if origin is dict:
        if not isinstance(value, dict):
            return False
        if len(args) != 2:
            return True
        key_hint, val_hint = args
        return all(
            check_value_against_hint(k, key_hint)
            and check_value_against_hint(v, val_hint)
            for k, v in value.items()
        )

    # Handle parameterized lists such as list[str].
    if origin is list:
        if not isinstance(value, list):
            return False
        if len(args) != 1:
            return True
        item_hint = args[0]
        return all(check_value_against_hint(item, item_hint) for item in value)

    # Handle concrete runtime types while preventing bool from passing as int/float.
    if isinstance(unwrapped, type):
        if unwrapped in (int, float) and isinstance(value, bool):
            return False
        return isinstance(value, unwrapped)

    return False


def validate_webhook_payload(
    payload: Mapping[str, Any],
    schema: type[Any],
) -> list[str]:
    """Validate a webhook payload against a TypedDict schema.

    Args:
        payload: Incoming dictionary-like payload to inspect.
        schema: TypedDict class defining expected keys and type annotations.

    Returns:
        A list of error descriptions. An empty list indicates a valid payload.
    """
    if not isinstance(payload, Mapping):
        return [f"Payload must be a mapping, got {type(payload).__name__}."]

    errors: list[str] = []
    field_hints = get_type_hints(schema)
    required_keys: frozenset[str] = getattr(
        schema, "__required_keys__", frozenset(field_hints.keys())
    )

    # Check every declared field for presence (if required) and type compliance.
    for field_name, field_hint in field_hints.items():
        if field_name not in payload:
            if field_name in required_keys:
                errors.append(f"Missing required field '{field_name}'.")
            continue

        field_value = payload[field_name]
        if not check_value_against_hint(field_value, field_hint):
            errors.append(
                f"Field '{field_name}' expected {field_hint!r}, "
                f"got {type(field_value).__name__} ({field_value!r})."
            )

    return errors


def run_validator_demo() -> None:
    """Validate sample webhook payloads and display all collected diagnostics."""
    sample_events: list[tuple[str, dict[str, Any]]] = [
        (
            "Valid capture event",
            {
                "event_id": "evt_2026_9012",
                "amount": 1499.50,
                "currency": "INR",
                "metadata": {"order_ref": "ORD-8821", "channel": "upi"},
            },
        ),
        (
            "Valid minimal event without metadata",
            {
                "event_id": "evt_2026_9013",
                "amount": 250,
                "currency": "USD",
            },
        ),
        (
            "Invalid event with multiple schema violations",
            {
                "amount": True,
                "currency": "JPY",
                "metadata": "not-a-dict",
            },
        ),
    ]

    for label, event_payload in sample_events:
        issues = validate_webhook_payload(event_payload, PaymentEvent)
        print(f"Case: {label}")
        if not issues:
            print("  Status: VALID")
        else:
            print("  Status: INVALID")
            for issue in issues:
                print(f"    - {issue}")


if __name__ == "__main__":
    run_validator_demo()
