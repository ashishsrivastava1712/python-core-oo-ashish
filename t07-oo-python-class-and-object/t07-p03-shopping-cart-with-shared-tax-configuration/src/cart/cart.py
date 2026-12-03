"""Problem 7.3: Shopping Cart with Shared Tax Configuration (Medium).

Problem:
    Design a shopping cart class where every cart shares a class-level tax
    rate (``TAX_RATE = 0.18``) while keeping each cart's item list isolated,
    supporting an alternate ``from_items`` constructor, a static currency
    formatter, and computed ``subtotal``, ``tax``, and ``total`` properties.

Approach:
    1. Store ``TAX_RATE = 0.18`` as a class attribute and initialize a fresh
       ``self.items`` list per instance inside ``__init__``.
    2. Provide ``add_item(name, price, qty=1)`` to validate and append items.
    3. Provide ``@classmethod from_items(cls, items)`` to construct a cart
       directly from an iterable of ``(name, price, qty)`` tuples.
    4. Provide ``@staticmethod format_money(value)`` to format amounts cleanly.
    5. Expose ``subtotal``, ``tax``, and ``total`` as read-only ``@property``
       methods so values always stay in sync with ``self.items``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations


class Cart:
    """Shopping cart with shared class-level tax rate and computed totals."""

    # Class attribute shared across all Cart instances.
    TAX_RATE: float = 0.18

    def __init__(self) -> None:
        """Create an empty shopping cart with its own instance item list."""
        # Each cart gets its own list so carts never leak items into each other.
        self.items: list[tuple[str, int | float, int]] = []

    def add_item(self, name: str, price: int | float, qty: int = 1) -> None:
        """Add an item to the cart after validating price and quantity.

        Args:
            name: Product display name.
            price: Unit price (must be non-negative).
            qty: Number of units (must be positive).

        Raises:
            ValueError: If ``price < 0`` or ``qty <= 0``.
        """
        if price < 0:
            raise ValueError("Item price cannot be negative")
        if qty <= 0:
            raise ValueError("Item quantity must be positive")

        self.items.append((name, price, qty))

    @classmethod
    def from_items(cls, items: list[tuple[str, int | float, int]]) -> Cart:
        """Alternate constructor that builds a ``Cart`` from existing items.

        Args:
            items: List of ``(name, price, qty)`` tuples.

        Returns:
            A populated ``Cart`` instance.
        """
        cart = cls()
        for name, price, qty in items:
            cart.add_item(name, price, qty)
        return cart

    @staticmethod
    def format_money(value: int | float) -> str:
        """Format a numeric amount as a 2-decimal INR currency string.

        Args:
            value: Monetary amount to format.

        Returns:
            Formatted string such as ``"INR 177.00"``.
        """
        return f"INR {value:.2f}"

    @property
    def subtotal(self) -> int | float:
        """Return the pre-tax sum of ``price * qty`` across all cart items."""
        return sum(price * qty for _, price, qty in self.items)

    @property
    def tax(self) -> float:
        """Return the tax amount calculated using ``self.TAX_RATE``."""
        return round(self.subtotal * self.TAX_RATE, 2)

    @property
    def total(self) -> float:
        """Return the final payable amount (``subtotal + tax``)."""
        return round(self.subtotal + self.tax, 2)
