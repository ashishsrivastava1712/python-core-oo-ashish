"""Problem 5.3: E-Commerce Toolkit Package Layout — Stock Module (Medium).

Problem:
    Provide simple inventory checks and stock reservation helpers inside the
    ``ecom.inventory`` subpackage.

Approach:
    1. Implement ``is_in_stock(inventory, sku, qty=1)`` to check whether
       enough units are available for a given SKU.
    2. Implement ``reserve_stock(inventory, sku, qty=1)`` to deduct units
       when available or raise ``ValueError`` if stock is insufficient.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations


def is_in_stock(inventory: dict[str, int], sku: str, qty: int = 1) -> bool:
    """Return True if at least ``qty`` units of ``sku`` are in ``inventory``.

    Args:
        inventory: Mapping of product SKU to available unit count.
        sku: Product SKU identifier to check.
        qty: Requested number of units (must be positive).

    Returns:
        True if available stock is greater than or equal to ``qty``.

    Raises:
        ValueError: If ``qty`` is not positive.
    """
    if qty <= 0:
        raise ValueError("qty must be positive")

    # Missing SKUs default to 0 available units.
    return inventory.get(sku, 0) >= qty


def reserve_stock(inventory: dict[str, int], sku: str, qty: int = 1) -> int:
    """Reserve ``qty`` units of ``sku`` and return the remaining stock count.

    Args:
        inventory: Mutable mapping of product SKU to available unit count.
        sku: Product SKU identifier to reserve.
        qty: Number of units to deduct (must be positive).

    Returns:
        Remaining stock count for ``sku`` after reservation.

    Raises:
        ValueError: If ``qty`` is not positive or stock is insufficient.
    """
    if not is_in_stock(inventory, sku, qty):
        raise ValueError(f"Insufficient stock for SKU '{sku}'")

    # Deduct the reserved quantity in place and return the updated count.
    inventory[sku] -= qty
    return inventory[sku]
