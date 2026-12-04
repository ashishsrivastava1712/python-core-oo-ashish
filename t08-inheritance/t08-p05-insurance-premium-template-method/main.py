"""Problem 8.5: Insurance Premium Engine — Runner (Hard).

Problem:
    Run the workbook sample premium calculations for ``HealthPolicy`` and
    ``MotorPolicy``.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed.
    2. Print ``HealthPolicy(age=45, sum_insured=500000, smoker=True).premium()``
       (``7500.0``) and ``MotorPolicy(idv=600000, ncb_pct=20).premium()``
       (``14400.0``).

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

from insurance import HealthPolicy, MotorPolicy


def main() -> None:
    """Compute and print sample HealthPolicy and MotorPolicy premiums."""
    health = HealthPolicy(age=45, sum_insured=500000, smoker=True)
    motor = MotorPolicy(idv=600000, ncb_pct=20)

    print(health.premium())
    print(motor.premium())


if __name__ == "__main__":
    main()
