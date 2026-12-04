"""Flooring Cost Estimator package exports.

Problem:
    Expose the shape hierarchy and polymorphic cost estimator at the package
    level for clean imports.

Approach:
    Re-export `Shape`, `Rectangle`, `Circle`, `Triangle`, and `estimate_cost`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from flooring.estimator import estimate_cost
from flooring.shapes import Circle, Rectangle, Shape, Triangle

__all__ = ["Shape", "Rectangle", "Circle", "Triangle", "estimate_cost"]
