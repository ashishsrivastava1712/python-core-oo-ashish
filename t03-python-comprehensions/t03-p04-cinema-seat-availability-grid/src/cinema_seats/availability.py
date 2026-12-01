"""Cinema Seat Availability Grid (Topic 3.4 - Intermediate).

Problem:
    Given a 2D cinema seating grid where ``1`` means booked and ``0`` means
    free, use comprehensions to compute:
      1. ``free_seats``: labels such as ``'A2', 'B1', 'B2', 'C3'`` via a
         nested list comprehension.
      2. ``row_occupancy``: percentage of booked seats in each row (rounded
         to 1 decimal place).
      3. ``col_occupancy``: percentage of booked seats in each column using
         ``zip(*grid)`` to transpose rows into columns.

Approach:
    1. Validate that the grid is non-empty and rectangular.
    2. Use ``chr(ord('A') + row_idx)`` with 1-based column indices inside a
       nested list comprehension to list every unbooked (``0``) seat.
    3. Compute ``round(sum(row) / len(row) * 100, 1)`` for each row.
    4. Transpose the grid via ``zip(*grid)`` and compute column occupancy
       percentages with the same formula.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations


def analyze_seats(
    grid: list[list[int]],
) -> tuple[list[str], list[float], list[float]]:
    """Compute free seat labels, row occupancy %, and column occupancy %.

    Args:
        grid: Rectangular 2D list of ``0`` (free) and ``1`` (booked) seats.

    Returns:
        A tuple ``(free_seats, row_occupancy, col_occupancy)``.

    Raises:
        ValueError: If ``grid`` is empty or has uneven row lengths.
    """
    if not grid or not grid[0]:
        raise ValueError("Seat grid must not be empty.")

    row_len = len(grid[0])
    if any(len(row) != row_len for row in grid):
        raise ValueError("All rows in the seat grid must have the same length.")

    # Nested comprehension: rows become letters A, B, C... and columns are 1-based.
    free_seats = [
        f"{chr(ord('A') + row_idx)}{col_idx}"
        for row_idx, row in enumerate(grid)
        for col_idx, booked in enumerate(row, start=1)
        if booked == 0
    ]

    # Row occupancy: percentage of 1s (booked seats) in each row.
    row_occupancy = [
        round((sum(row) / len(row)) * 100, 1)
        for row in grid
    ]

    # Column occupancy: zip(*grid) transposes rows into column tuples.
    col_occupancy = [
        round((sum(col) / len(col)) * 100, 1)
        for col in zip(*grid)
    ]

    return free_seats, row_occupancy, col_occupancy


if __name__ == "__main__":
    sample_grid = [
        [1, 0, 1],  # Row A: A2 free -> 2/3 booked = 66.7%
        [0, 0, 1],  # Row B: B1, B2 free -> 1/3 booked = 33.3%
        [1, 1, 0],  # Row C: C3 free -> 2/3 booked = 66.7%
    ]
    free, row_occ, col_occ = analyze_seats(sample_grid)
    print(f"free_seats = {free}")
    print(f"row_occupancy = {row_occ}")
    print(f"col_occupancy = {col_occ}")
