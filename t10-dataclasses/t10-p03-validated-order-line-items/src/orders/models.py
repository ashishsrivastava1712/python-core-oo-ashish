"""Problem 10.3: Order with Validated Line Items — Order Models (Medium).

Problem:
    An order management service models orders made of line items. Invalid
    line items (non-positive quantity or negative unit price) must be rejected
    immediately on construction, and an `Order` must expose a computed `total`.

Approach:
    1. Define `@dataclass class LineItem(sku, qty, unit_price)` and validate
       `qty > 0` and `unit_price >= 0` inside `__post_init__`.
    2. Define `@dataclass class Order(order_id, items)` with a `@property`
       `total` that sums `item.qty * item.unit_price` across all items.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class LineItem:
    """Single validated item line inside a customer order."""

    sku: str
    qty: int
    unit_price: float

    def __post_init__(self) -> None:
        """Validate quantity and unit price right after dataclass `__init__`.

        Raises:
            ValueError: If `qty <= 0` or `unit_price < 0`.
        """
        # Reject zero or negative quantities with the SKU in the error message.
        if self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")

        # Unit prices cannot be negative (0.0 is allowed for free items).
        if self.unit_price < 0:
            raise ValueError(
                f"unit_price must be non-negative for sku {self.sku}"
            )

    @property
    def subtotal(self) -> float:
        """Return the extended cost for this line item (`qty * unit_price`)."""
        return float(self.qty * self.unit_price)


@dataclass
class Order:
    """Customer order containing a list of validated `LineItem` records."""

    order_id: str
    items: list[LineItem] = field(default_factory=list)

    @property
    def total(self) -> float:
        """Return the total monetary value of all line items in the order."""
        return float(sum(item.subtotal for item in self.items))
