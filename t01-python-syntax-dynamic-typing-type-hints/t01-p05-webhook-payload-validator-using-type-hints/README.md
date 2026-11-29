# P05 - Webhook Payload Validator Using Type Hints

## Problem Overview

Validate incoming payment webhook payloads against a `TypedDict` schema at runtime using Python's type-hint introspection APIs (`get_type_hints`, `get_origin`, and `get_args`) and collect every schema violation into a list of descriptive error strings.

## Requirements

- Define `PaymentEvent` using `TypedDict` with required fields `event_id`, `amount`, and `currency`.
- Support an optional `metadata` mapping field (`dict[str, Any] | None`).
- Constrain accepted currencies using `Literal["INR", "USD", "EUR", "GBP"]`.
- Introspect the schema dynamically using `get_type_hints`, `get_origin`, and `get_args`.
- Return all validation errors as a `list[str]` (empty list when valid).

## Approach

- `PaymentEvent` inherits required keys from `_RequiredPaymentFields` and declares `metadata` as optional (`total=False`), ensuring native compatibility across Python 3.10+.
- `check_value_against_hint` recursively evaluates `Any`, `NoneType`, `Union` / `|`, `Literal`, `dict[K, V]`, `list[T]`, and concrete types while explicitly rejecting `bool` for `int`/`float` annotations.
- `validate_webhook_payload` inspects `__required_keys__` and resolved annotations, gathering all missing fields and type mismatches in a single pass.

## Package Structure

```text
t01-p05-webhook-payload-validator-using-type-hints/
├── README.md
├── pyproject.toml
├── requirements-dev.txt
└── src/
    └── payment_validator/
        ├── __init__.py
        └── validator.py
```

## Usage

Run the demonstration from the Topic 1 directory:

```powershell
python t01-p05-webhook-payload-validator-using-type-hints/src/payment_validator/validator.py
```

Or call the validator programmatically:

```python
from payment_validator import PaymentEvent, validate_webhook_payload

errors = validate_webhook_payload(
    {"event_id": "evt_2026_9012", "amount": 1499.50, "currency": "INR"},
    PaymentEvent,
)
assert errors == []
```

## Sample Output

```text
Case: Valid capture event
  Status: VALID
Case: Valid minimal event without metadata
  Status: VALID
Case: Invalid event with multiple schema violations
  Status: INVALID
    - Missing required field 'event_id'.
    - Field 'amount' expected int | float, got bool (True).
    - Field 'currency' expected typing.Literal['INR', 'USD', 'EUR', 'GBP'], got str ('JPY').
    - Field 'metadata' expected dict[str, typing.Any] | None, got str ('not-a-dict').
```

## Quality Checks

```powershell
ruff check t01-p05-webhook-payload-validator-using-type-hints/src
black --check t01-p05-webhook-payload-validator-using-type-hints/src
mypy t01-p05-webhook-payload-validator-using-type-hints/src
```
