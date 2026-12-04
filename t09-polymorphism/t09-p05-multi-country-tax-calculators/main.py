"""Problem 9.5: Multi-Country Tax Calculators — Main Demo (Hard).

Problem:
    Demonstrate calculating regional taxes for India (18% GST), UAE (5% VAT),
    and California (7.25% sales tax) using `@register` policy dispatch.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Compute tax on 1000 INR ('IN'), 1000 AED ('AE'), and 1000 USD ('US-CA').
    3. Print the exact `Money(...)` results matching the workbook output.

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

from tax import Money, tax_for


def main() -> None:
    """Compute and print sample taxes across IN, AE, and US-CA."""
    print(tax_for("IN", Money(1000, "INR")))
    print(tax_for("AE", Money(1000, "AED")))
    print(tax_for("US-CA", Money(1000, "USD")))


if __name__ == "__main__":
    main()
