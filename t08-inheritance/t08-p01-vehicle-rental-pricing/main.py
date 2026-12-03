"""Problem 8.1: Vehicle Rental Pricing — Runner (Easy).

Problem:
    Run the workbook sample rental calculation for a ``Car`` and a ``Bike``
    rented for 3 days.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed.
    2. Print ``Car("Sedan").rent_cost(3)`` (``6900``) and
       ``Bike("Cruiser").rent_cost(3)`` (``1500``).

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

from vehicle import Bike, Car


def main() -> None:
    """Compute and print 3-day rental costs for a Car and a Bike."""
    car = Car("Sedan")
    bike = Bike("Cruiser")

    print(car.rent_cost(3))
    print(bike.rent_cost(3))


if __name__ == "__main__":
    main()
