"""Problem 9.1: Flooring Cost Estimator — Shape Hierarchy (Easy).

Problem:
    A flooring contractor measures rooms shaped as rectangles, circles, and
    triangles. Each room needs to compute its own floor area so a single
    cost estimator can total any mix of room shapes without type checks.

Approach:
    1. Define a base `Shape` class with an `area()` method contract.
    2. Implement `Rectangle`, `Circle`, and `Triangle` subclasses that each
       override `area()` with their own geometric formula.
    3. Validate that dimensions are positive numbers so invalid rooms fail
       early with a clear `ValueError`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

import math


class Shape:
    """Base class representing a 2D room shape that can report its area."""

    def area(self) -> float:
        """Return the area of the shape in square metres.

        Returns:
            Area as a floating-point number.

        Raises:
            NotImplementedError: If a subclass does not override `area()`.
        """
        raise NotImplementedError("Subclasses must implement area().")


class Rectangle(Shape):
    """Rectangular room defined by its width and height in metres."""

    def __init__(self, width: float, height: float) -> None:
        """Create a rectangle with positive width and height.

        Args:
            width: Horizontal dimension in metres.
            height: Vertical dimension in metres.

        Raises:
            ValueError: If width or height is not positive.
        """
        # Guard against zero or negative dimensions.
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive numbers.")
        self.width = float(width)
        self.height = float(height)

    def area(self) -> float:
        """Return the rectangle's area (`width * height`)."""
        return self.width * self.height


class Circle(Shape):
    """Circular room defined by its radius in metres."""

    def __init__(self, radius: float) -> None:
        """Create a circle with a positive radius.

        Args:
            radius: Distance from the center to the edge in metres.

        Raises:
            ValueError: If radius is not positive.
        """
        # A valid circle must have a strictly positive radius.
        if radius <= 0:
            raise ValueError("Radius must be a positive number.")
        self.radius = float(radius)

    def area(self) -> float:
        """Return the circle's area (`pi * radius^2`)."""
        return math.pi * (self.radius ** 2)


class Triangle(Shape):
    """Triangular room defined by its base and height in metres."""

    def __init__(self, base: float, height: float) -> None:
        """Create a triangle with positive base and height.

        Args:
            base: Length of the base in metres.
            height: Perpendicular height in metres.

        Raises:
            ValueError: If base or height is not positive.
        """
        # Both base and height must be positive for a valid triangle.
        if base <= 0 or height <= 0:
            raise ValueError("Base and height must be positive numbers.")
        self.base = float(base)
        self.height = float(height)

    def area(self) -> float:
        """Return the triangle's area (`0.5 * base * height`)."""
        return 0.5 * self.base * self.height
