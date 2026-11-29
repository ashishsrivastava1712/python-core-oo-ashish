"""Webhook Payload Validator Using Type Hints (Topic 1.5 - Hard).

Problem:
    Validate incoming payment webhook JSON dictionaries at runtime against a
    ``TypedDict`` schema (``PaymentEvent``) using Python's type-introspection
    helpers: ``get_type_hints``, ``get_origin``, and ``get_args``.

Approach:
    1. Define ``PaymentEvent`` with required fields (``event_id``, ``amount``,
       ``currency``) and an optional ``metadata: NotRequired[dict[str, str]]``.
    2. Inspect field annotations via ``get_type_hints(schema, include_extras=True)``.
    3. Unwrap ``NotRequired[T]`` to determine whether a missing field is an
       error or allowed to be absent.
    4. Validate ``Literal[...]`` membership, generic ``dict[K, V]`` key/value
       types, and plain built-in types (rejecting ``bool`` where ``int`` is
       expected).
    5. Collect and return all human-readable error strings in a list.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

from typing import Any, Literal, NotRequired, TypedDict, get_args, get_origin, get_type_hints


class PaymentEvent(TypedDict):
    """Expected webhook payload schema for payment notifications."""

    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]


def _check_value(field: str, value: Any, expected_type: Any) -> str | None:
    """Validate a single field value against its annotated type.

    Args:
        field: Field name being validated (used in error messages).
        value: Runtime value from the webhook payload.
        expected_type: Type annotation resolved from the schema.

    Returns:
        An error message string if validation fails, or ``None`` if valid.
    """
    origin = get_origin(expected_type)
    args = get_args(expected_type)

    # Case 1: Literal['INR', 'USD'] -> value must be one of the allowed choices.
    if origin is Literal:
        if value not in args:
            allowed = ", ".join(str(item) for item in args)
            return f"{field}: expected one of {allowed}, got {value}"
        return None

    # Case 2: dict[K, V] -> must be a dict whose keys and values match K and V.
    if origin is dict:
        if not isinstance(value, dict):
            return f"{field}: expected dict, got {type(value).__name__}"
        if len(args) == 2:
            key_type, val_type = args
            for key, item in value.items():
                if not isinstance(key, key_type) or not isinstance(item, val_type):
                    return (
                        f"{field}: expected dict[{key_type.__name__}, "
                        f"{val_type.__name__}], got invalid entry ({key!r}: {item!r})"
                    )
        return None

    # Case 3: Plain runtime types like str, int, float, bool.
    if isinstance(expected_type, type):
        # In Python bool subclasses int, so explicitly reject bool for int fields.
        if expected_type is int and isinstance(value, bool):
            return f"{field}: expected int, got bool"
        if not isinstance(value, expected_type):
            return f"{field}: expected {expected_type.__name__}, got {type(value).__name__}"

    return None


def validate(payload: dict[str, Any], schema: type) -> list[str]:
    """Validate a dictionary payload against a ``TypedDict`` schema.

    Args:
        payload: Incoming dictionary (e.g., parsed webhook JSON).
        schema: ``TypedDict`` class describing the expected fields and types.

    Returns:
        List of error messages. An empty list means the payload is valid.
    """
    errors: list[str] = []

    # Resolve all annotations on the TypedDict, preserving NotRequired wrappers.
    hints = get_type_hints(schema, include_extras=True)
    required_keys: frozenset[str] = getattr(schema, "__required_keys__", frozenset(hints))

    for field, field_type in hints.items():
        # Unwrap NotRequired[T] so we can inspect the inner type T.
        is_optional = field not in required_keys
        if get_origin(field_type) is NotRequired:
            is_optional = True
            field_type = get_args(field_type)[0]

        # Check presence before validating the field's value.
        if field not in payload:
            if not is_optional:
                errors.append(f"{field}: missing required field")
            continue

        # Validate the runtime value against the resolved type hint.
        error = _check_value(field, payload[field], field_type)
        if error is not None:
            errors.append(error)

    return errors


if __name__ == "__main__":
    bad_payload: dict[str, Any] = {
        "event_id": 123,
        "amount": "500",
        "currency": "EUR",
    }
    print(validate(bad_payload, PaymentEvent))
