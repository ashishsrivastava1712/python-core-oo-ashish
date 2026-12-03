"""Problem 7.2: Employee Directory Record — Runner (Easy).

Problem:
    Demonstrate the difference between ``str(emp)`` and ``repr(emp)`` using
    the workbook sample employee record.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed.
    2. Create ``Employee(101, "Asha", "Engineering", 80000)`` and print both
       ``str(emp)`` and ``repr(emp)``.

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

from employee import Employee


def main() -> None:
    """Print both user-friendly and developer representations of an Employee."""
    emp = Employee(101, "Asha", "Engineering", 80000)

    # str() calls __str__ (friendly display); repr() calls __repr__ (debugging).
    print(str(emp))
    print(repr(emp))


if __name__ == "__main__":
    main()
