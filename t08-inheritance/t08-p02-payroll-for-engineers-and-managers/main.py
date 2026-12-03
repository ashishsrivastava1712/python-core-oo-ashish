"""Problem 8.2: Payroll for Engineers and Managers — Runner (Easy).

Problem:
    Run the workbook sample payroll calculation for an ``Engineer`` and a
    ``Manager``.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed.
    2. Compute monthly pay for ``Engineer("Asha", 80000, bonus_pct=10)``
       (``88000.0``) and ``Manager("Ravi", 100000, team_size=5)``
       (``110000``).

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

from payroll import Engineer, Manager


def main() -> None:
    """Compute and print monthly pay for a sample Engineer and Manager."""
    engineer = Engineer("Asha", 80000, bonus_pct=10)
    manager = Manager("Ravi", 100000, team_size=5)

    print(engineer.monthly_pay())
    print(manager.monthly_pay())


if __name__ == "__main__":
    main()
