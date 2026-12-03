"""Problem 7.3: Shopping Cart with Shared Tax Configuration — Runner (Medium).

Problem:
    Run the workbook sample scenario showing ``Cart.from_items`` and its
    computed ``subtotal``, ``tax``, and ``total`` properties.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed.
    2. Build a cart with items totaling 150 and print
       ``cart.subtotal``, ``cart.tax``, and ``cart.total`` -> ``150 27.0 177.0``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure local 'src' folder is importable when running `python main.py` directly.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from cart import Cart


def main() -> None:
    """Create a sample cart and print its subtotal, tax, and total."""
    cart = Cart.from_items([("Notebook", 100, 1), ("Pen", 25, 2)])
    print(cart.subtotal, cart.tax, cart.total)


if __name__ == "__main__":
    main()
