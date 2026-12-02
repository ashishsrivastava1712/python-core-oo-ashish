"""Cinema Seat Availability Grid package initialization.

Exports the seating analytics report schema and matrix evaluator for
listing open seats and computing row and column occupancy metrics.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from cinema_seats.availability import SeatReport, evaluate_seating_matrix

__all__ = ["SeatReport", "evaluate_seating_matrix"]
