"""Problem 7.1: Savings Account Basics — Runner (Easy).

Problem:
    Run the workbook sample scenario for ``Account`` demonstrating valid
    deposit/withdrawal operations and overdraft protection.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed so the
       script runs directly via ``python main.py``.
    2. Create an account with balance 1000, deposit 500, withdraw 200, print
       the updated balance (``1300``), then attempt an overdraft withdrawal
       and print ``ValueError: Insufficient balance``.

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

from account import Account


def main() -> None:
    """Execute the savings account sample scenario."""
    # Step 1: Open an account with 1000, deposit 500, and withdraw 200.
    acc = Account("Asha", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.balance)

    # Step 2: Attempt an overdraft withdrawal and display the raised error.
    try:
        acc.withdraw(2000)
    except ValueError as err:
        print(f"ValueError: {err}")


if __name__ == "__main__":
    main()
