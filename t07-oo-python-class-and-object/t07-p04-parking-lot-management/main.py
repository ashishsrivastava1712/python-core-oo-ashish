"""Problem 7.4: Parking Lot Management — Runner (Medium).

Problem:
    Run the workbook sample scenario for ``ParkingLot`` demonstrating ticket
    issuance, full-lot error handling, fee calculation on exit, and updated
    ``available_slots``.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed.
    2. Create a 2-slot lot, park 2 cars (tickets ``1`` and ``2``), attempt a
       3rd car (prints ``LotFullError: No free slots``), exit ticket 1 after
       3 hours (prints ``90``), and print remaining ``available_slots`` (``1``).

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

from parking import LotFullError, ParkingLot


def main() -> None:
    """Execute the parking lot sample workflow."""
    lot = ParkingLot(capacity=2)

    # Park two vehicles and print their sequential ticket IDs.
    t1 = lot.park("KA01AB1234")
    print(t1)
    t2 = lot.park("KA01CD5678")
    print(t2)

    # Attempting to park a third vehicle should raise LotFullError.
    try:
        lot.park("KA01EF9999")
    except LotFullError as err:
        print(f"LotFullError: {err}")

    # Vehicle 1 leaves after 3 hours -> fee is 3 * 30 = 90, 1 slot becomes free.
    fee = lot.leave(t1, hours=3)
    print(fee)
    print(lot.available_slots)


if __name__ == "__main__":
    main()
