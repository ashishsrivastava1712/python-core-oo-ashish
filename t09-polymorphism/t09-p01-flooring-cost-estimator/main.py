"""Problem 9.1: Flooring Cost Estimator — Main Demo (Easy).

Problem:
    Demonstrate polymorphic area and flooring cost calculation for a mixed
    collection of rectangular, circular, and triangular rooms.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Build the sample list of rooms: Rectangle(5, 4), Circle(2), and
       Triangle(base=6, height=3).
    3. Call `estimate_cost(shapes, rate_per_sqm=50)` and print the exact
       workbook summary output.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from pathlib import Path
import sys

# Ensure the local `src/` folder is importable when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from flooring import Circle, Rectangle, Shape, Triangle, estimate_cost


def main() -> None:
    """Run the sample flooring cost calculation and print results."""
    # Sample rooms from the workbook specification.
    shapes: list[Shape] = [
        Rectangle(5, 4),
        Circle(2),
        Triangle(base=6, height=3),
    ]

    # Estimate areas and total cost at 50 per square metre.
    areas, total_area, cost = estimate_cost(shapes, rate_per_sqm=50)

    print(f"areas = {areas}")
    print(f"total_area = {total_area}")
    print(f"cost = {cost}")


if __name__ == "__main__":
    main()
