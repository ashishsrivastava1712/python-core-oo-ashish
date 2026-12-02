"""Problem 5.4: Payment Provider Loader — Razorpay Provider (Hard).

Problem:
    Implement the Razorpay payment provider module loaded dynamically by
    ``payments.loader.get_provider("razorpay")``.

Approach:
    1. Define ``charge(amount)`` returning ``f"Charged {amount} via razorpay"``.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations


def charge(amount: float) -> str:
    """Process a payment charge using the Razorpay gateway.

    Args:
        amount: Positive payment amount to charge.

    Returns:
        Confirmation message describing the charged amount and provider.

    Raises:
        ValueError: If ``amount`` is not positive.
    """
    # Reject zero or negative charges before calling the gateway.
    if amount <= 0:
        raise ValueError("amount must be positive")

    return f"Charged {amount} via razorpay"
