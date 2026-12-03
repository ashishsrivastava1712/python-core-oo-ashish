"""Problem 7.4: Parking Lot Management — Package Root (Medium).

Problem:
    Re-export ``ParkingLot``, ``LotFullError``, and ``InvalidTicketError``
    from the ``parking`` package.

Approach:
    1. Import the class and custom exceptions from ``.parking`` and define
       ``__all__``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .parking import InvalidTicketError, LotFullError, ParkingLot

__all__ = ["InvalidTicketError", "LotFullError", "ParkingLot"]
