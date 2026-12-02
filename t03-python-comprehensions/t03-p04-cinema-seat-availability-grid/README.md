# T03-P04: Cinema Seat Availability Grid

**Difficulty:** Intermediate

## Problem Overview

A movie ticketing system stores auditorium bookings as a 2D matrix where `1` represents a reserved seat and `0` represents an open seat. The service must return human-readable open seat codes (`A1`, `B2`, etc.) along with row-wise and column-wise occupancy percentages.

## Approach

1. Validate that the input matrix is non-empty, rectangular, within rows A-Z, and contains only `0` or `1`.
2. Use a nested list comprehension over `enumerate(seat_matrix)` and `enumerate(row, start=1)` to flatten unbooked positions into seat codes.
3. Calculate row occupancy percentages with a list comprehension rounded to one decimal place.
4. Transpose the matrix using `zip(*seat_matrix, strict=True)` inside a comprehension to derive column occupancy percentages.

## Sample Input

```python
auditorium_grid = [
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 0, 1, 1],
]
```

## Sample Output

```python
open_seats = ["A3", "B1", "B3", "B4", "C2"]
row_occupancy_pct = [75.0, 25.0, 75.0]
column_occupancy_pct = [66.7, 66.7, 33.3, 66.7]
```

## Running the Module

```powershell
$env:PYTHONPATH = "src"
python -m cinema_seats.availability
```

Or run directly:

```powershell
python src/cinema_seats/availability.py
```
