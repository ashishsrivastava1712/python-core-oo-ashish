"""Problem 9.2: Checkout with Card, UPI and Wallet — Duck-Typed Checkout (Easy).

Problem:
    Execute a payment amount across any sequence of payment method objects
    that provide a `.pay(amount)` method, without requiring inheritance.

Approach:
    1. Loop through each object in `methods`.
    2. Rely on duck typing: call `method.pay(amount)` directly without
       checking class types or shared base classes.
    3. Collect and return all receipt strings in order.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from typing import Any


def checkout(methods: list[Any], amount: float) -> list[str]:
    """Run `pay(amount)` on each payment method using duck typing.

    Args:
        methods: List of objects that each implement a `.pay(amount)` method.
        amount: Transaction amount to pass to each payment method.

    Returns:
        List of receipt strings returned by each payment method.
    """
    # Duck typing in action: any object with a compatible `.pay(amount)` method works.
    return [method.pay(amount) for method in methods]
