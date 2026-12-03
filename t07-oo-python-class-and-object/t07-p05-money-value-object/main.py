"""Problem 7.5: Money Value Object — Runner (Hard).

Problem:
    Run the workbook sample scenario for ``Money`` demonstrating addition,
    integer multiplication, sorting, and cross-currency error handling.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed.
    2. Run addition (``Money(150.50, 'INR')``), multiplication
       (``Money(300.00, 'INR')``), sorting
       (``[Money(50.50, 'INR'), Money(100.00, 'INR')]``), and cross-currency
       addition (``CurrencyMismatchError: cannot add USD to INR``).

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

import sys
from decimal import Decimal
from pathlib import Path

# Ensure local 'src' folder is importable when running `python main.py` directly.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from money import CurrencyMismatchError, Money


def main() -> None:
    """Execute the Money value object sample operations."""
    m1 = Money(Decimal("100.00"), "INR")
    m2 = Money(Decimal("50.50"), "INR")
    usd = Money(Decimal("10.00"), "USD")

    # 1. Same-currency addition
    print(m1 + m2)

    # 2. Integer scaling
    print(m1 * 3)

    # 3. Sorting same-currency Money values using __lt__
    print(sorted([m1, m2]))

    # 4. Cross-currency addition must raise CurrencyMismatchError
    try:
        _ = usd + m1
    except CurrencyMismatchError as err:
        print(f"CurrencyMismatchError: {err}")


if __name__ == "__main__":
    main()
