"""Problem 10.3: Order with Validated Line Items — Main Demo (Medium).

Problem:
    Demonstrate computing an `Order.total` from valid `LineItem` objects and
    verifying that `__post_init__` rejects a line item with non-positive qty.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Build an order totaling `1148.0` and print `order.total`.
    3. Try creating `LineItem('P2', 0, 299.0)` and print the caught `ValueError`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from orders import LineItem, Order


def main() -> None:
    """Run the validated order and line item demonstration."""
    # Valid order: 2 * 499.0 + 1 * 150.0 = 1148.0.
    order = Order(
        order_id="ORD-1001",
        items=[
            LineItem(sku="P1", qty=2, unit_price=499.0),
            LineItem(sku="P3", qty=1, unit_price=150.0),
        ],
    )
    print(order.total)

    # Invalid line item: qty=0 triggers __post_init__ validation.
    try:
        LineItem(sku="P2", qty=0, unit_price=299.0)
    except ValueError as err:
        print(f"{type(err).__name__}: {err}")


if __name__ == "__main__":
    main()
