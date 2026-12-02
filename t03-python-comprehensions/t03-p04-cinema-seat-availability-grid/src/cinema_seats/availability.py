"""Cinema Seat Availability Grid.

Evaluates a two-dimensional cinema booking grid (1 = booked, 0 = available)
using nested list comprehensions to flatten open seat identifiers (e.g., A2, B1),
compute per-row occupancy percentages, and transpose columns via ``zip(*grid)``
to compute per-column occupancy percentages.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypedDict


class SeatReport(TypedDict):
    """Structured availability and occupancy summary for a cinema auditorium."""

    open_seats: list[str]
    row_occupancy_pct: list[float]
    column_occupancy_pct: list[float]


def _validate_seat_matrix(seat_matrix: Sequence[Sequence[int]]) -> None:
    """Ensure the seat grid is non-empty, rectangular, and contains only 0 or 1."""
    if not seat_matrix or not seat_matrix[0]:
        raise ValueError("Seat matrix must contain at least one row and one seat.")

    expected_width = len(seat_matrix[0])
    if len(seat_matrix) > 26:
        raise ValueError("Seat matrix supports at most 26 rows (A through Z).")

    for row_idx, row in enumerate(seat_matrix):
        if len(row) != expected_width:
            raise ValueError(
                f"Row {row_idx} has {len(row)} seats; expected {expected_width}."
            )
        for seat_state in row:
            if seat_state not in (0, 1):
                raise ValueError(
                    f"Invalid seat state {seat_state!r} in row {row_idx}; expected 0 or 1."
                )


def evaluate_seating_matrix(seat_matrix: Sequence[Sequence[int]]) -> SeatReport:
    """Compute open seat labels plus row-wise and column-wise occupancy percentages.

    Args:
        seat_matrix: 2D rectangular sequence of integers where ``1`` indicates
            a booked seat and ``0`` indicates an available seat.

    Returns:
        A ``SeatReport`` dictionary containing ``open_seats``,
        ``row_occupancy_pct``, and ``column_occupancy_pct``.

    Raises:
        ValueError: If the grid is empty, ragged, exceeds 26 rows, or holds values
            other than 0 and 1.
    """
    _validate_seat_matrix(seat_matrix)

    # Flatten 2D grid into human-readable labels for every unbooked seat (0)
    open_seats = [
        f"{chr(ord('A') + row_idx)}{seat_num}"
        for row_idx, row in enumerate(seat_matrix)
        for seat_num, seat_state in enumerate(row, start=1)
        if seat_state == 0
    ]

    # Compute percentage of booked seats in each horizontal row
    row_occupancy_pct = [
        round((sum(row) / len(row)) * 100.0, 1)
        for row in seat_matrix
    ]

    # Transpose rows into columns via zip(*seat_matrix) to score vertical seat columns
    column_occupancy_pct = [
        round((sum(column) / len(column)) * 100.0, 1)
        for column in zip(*seat_matrix, strict=True)
    ]

    return {
        "open_seats": open_seats,
        "row_occupancy_pct": row_occupancy_pct,
        "column_occupancy_pct": column_occupancy_pct,
    }


def run_demo() -> None:
    """Demonstrate cinema seat availability and occupancy analysis."""
    auditorium_grid = [
        [1, 1, 0, 1],
        [0, 1, 0, 0],
        [1, 0, 1, 1],
    ]

    report = evaluate_seating_matrix(auditorium_grid)
    print(f"Open seats           : {report['open_seats']}")
    print(f"Row occupancy (%)    : {report['row_occupancy_pct']}")
    print(f"Column occupancy (%) : {report['column_occupancy_pct']}")


if __name__ == "__main__":
    run_demo()
