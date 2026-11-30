"""Payment Webhook Validation Package.

Provides the PaymentEvent TypedDict schema and runtime type-hint inspection
helpers to validate incoming webhook payloads and report all schema errors.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

from payment_validator.validator import (
    CurrencyCode,
    PaymentEvent,
    check_value_against_hint,
    validate_webhook_payload,
)

__all__ = [
    "CurrencyCode",
    "PaymentEvent",
    "check_value_against_hint",
    "validate_webhook_payload",
]
