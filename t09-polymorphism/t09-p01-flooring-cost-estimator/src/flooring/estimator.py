"""Problem 9.1: Flooring Cost Estimator — Polymorphic Cost Calculator (Easy).

Problem:
    Compute the individual room areas, total floor area, and total flooring
    cost for a list of shapes without inspecting concrete shape types.

Approach:
    1. Validate that the rate per square metre is non-negative.
    2. Call `shape.area()` polymorphically on every shape in the list.
    3. Sum the unrounded areas for full accuracy, multiply by the unit rate,
       and round only the displayed/returned summary figures to 2 decimals.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from flooring.shapes import Shape


def estimate_cost(
    shapes: list[Shape],
    rate_per_sqm: float,
) -> tuple[list[float], float, float]:
    """Calculate per-room areas, total area, and total flooring cost.

    Args:
        shapes: List of `Shape` objects representing rooms to be floored.
        rate_per_sqm: Cost per square metre of flooring material.

    Returns:
        A tuple `(areas, total_area, cost)` where:
            - `areas` is the list of individual room areas rounded to 2 decimals.
            - `total_area` is the total area rounded to 2 decimals.
            - `cost` is the total cost rounded to 2 decimals.

    Raises:
        ValueError: If `rate_per_sqm` is negative.
    """
    if rate_per_sqm < 0:
        raise ValueError("Rate per square metre cannot be negative.")

    # Call area() polymorphically on each shape — no isinstance() checks needed.
    raw_areas = [shape.area() for shape in shapes]

    # Sum exact unrounded areas first so rounding errors do not accumulate.
    raw_total_area = sum(raw_areas)
    raw_cost = raw_total_area * rate_per_sqm

    # Round each value cleanly to 2 decimal places for reporting.
    rounded_areas = [round(area, 2) for area in raw_areas]
    return rounded_areas, round(raw_total_area, 2), round(raw_cost, 2)
