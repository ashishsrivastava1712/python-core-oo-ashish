"""Problem 10.1: Retail Product Catalog Records — Main Demo (Easy).

Problem:
    Demonstrate creating immutable `Product` dataclass records, sorting them
    by price, and verifying that mutating a field raises `FrozenInstanceError`.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Create Mouse (499), Keyboard (1499), and Cable (199) products.
    3. Print the names sorted by price (`['Cable', 'Mouse', 'Keyboard']`).
    4. Attempt to reassign `price` and print the caught `FrozenInstanceError`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError
from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from catalog import Product, sort_by_price


def main() -> None:
    """Demonstrate sorting immutable Product records and mutation protection."""
    products = [
        Product(sku="P1", name="Mouse", price=499),
        Product(sku="P2", name="Keyboard", price=1499),
        Product(sku="P3", name="Cable", price=199),
    ]

    # Sort products by ascending price and print their names.
    sorted_names = [item.name for item in sort_by_price(products)]
    print(sorted_names)

    # Confirm that frozen=True blocks attribute reassignment.
    try:
        products[0].price = 599  # type: ignore[misc]
    except FrozenInstanceError as err:
        print(f"{type(err).__name__}: {err}")


if __name__ == "__main__":
    main()
