"""Problem 11.1: ATM Withdrawal Flow — Main Demo (Easy).

Problem:
    Demonstrate valid withdrawal, non-numeric input, and insufficient-funds
    handling using `try / except / else`.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Test `atm_withdraw(2000, raw_input)` with `'500'`, `'abc'`, and `'5000'`.
    3. Print the returned message for each attempt matching the workbook output.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations

from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from atm import atm_withdraw


def main() -> None:
    """Run the three sample ATM withdrawal scenarios."""
    starting_balance = 2000

    for raw_input in ("500", "abc", "5000"):
        _, message = atm_withdraw(starting_balance, raw_input)
        print(message)


if __name__ == "__main__":
    main()
