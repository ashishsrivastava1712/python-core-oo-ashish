"""Problem 9.2: Checkout with Card, UPI and Wallet — Main Demo (Easy).

Problem:
    Demonstrate duck-typed checkout across Card, UPI, and Wallet payment
    methods without any shared base class.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Create a CardPayment('1234'), UpiPayment('asha@upi'), and
       WalletPayment(700).
    3. Call `checkout(methods, 500)` and print the resulting receipt list.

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

from payments import CardPayment, UpiPayment, WalletPayment, checkout


def main() -> None:
    """Run the sample duck-typed checkout demonstration."""
    # Three unrelated classes that all implement `.pay(amount)`.
    methods = [
        CardPayment("1234"),
        UpiPayment("asha@upi"),
        WalletPayment(700),
    ]

    # Process 500 through each payment method and print the receipt list.
    receipts = checkout(methods, 500)
    print(receipts)


if __name__ == "__main__":
    main()
