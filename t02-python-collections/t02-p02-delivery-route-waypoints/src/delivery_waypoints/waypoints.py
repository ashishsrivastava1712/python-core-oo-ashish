"""Delivery Route Waypoints (Topic 2.2 - Easy).

Problem:
    Given a sequence of GPS coordinates ``(latitude, longitude)`` along a
    delivery route, unpack the ``start`` and ``end`` waypoints, compute the
    route's ``bounding_box = (min_lat, max_lat, min_lon, max_lon)``, and
    demonstrate that coordinate tuples are immutable (cannot be modified in
    place).

Approach:
    1. Reject an empty waypoint list with ``ValueError``.
    2. Unpack ``start`` and ``end`` coordinate tuples cleanly.
    3. Separate latitudes and longitudes to compute ``min`` and ``max`` bounds.
    4. Demonstrate tuple immutability by attempting item assignment inside a
       ``try / except TypeError`` block.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

Coordinate = tuple[float, float]
BoundingBox = tuple[float, float, float, float]


def analyze_route(
    waypoints: list[Coordinate],
) -> tuple[Coordinate, Coordinate, BoundingBox]:
    """Extract start, end, and geographic bounding box for a delivery route.

    Args:
        waypoints: Non-empty list of ``(latitude, longitude)`` tuples.

    Returns:
        A tuple ``(start, end, bounding_box)`` where ``bounding_box`` is
        ``(min_lat, max_lat, min_lon, max_lon)``.

    Raises:
        ValueError: If ``waypoints`` is empty.
    """
    if not waypoints:
        raise ValueError("Waypoints list must contain at least one coordinate.")

    # Unpack the first and last GPS coordinates (works even for a 1-point route).
    if len(waypoints) == 1:
        start = end = waypoints[0]
    else:
        start, *_, end = waypoints

    # Collect all latitudes and longitudes to compute the rectangular bounds.
    latitudes = [lat for lat, _ in waypoints]
    longitudes = [lon for _, lon in waypoints]
    bounding_box: BoundingBox = (
        min(latitudes),
        max(latitudes),
        min(longitudes),
        max(longitudes),
    )

    return start, end, bounding_box


def demonstrate_immutability(point: Coordinate) -> str:
    """Attempt to mutate a coordinate tuple and return the ``TypeError`` message.

    Args:
        point: A ``(latitude, longitude)`` tuple.

    Returns:
        The error message raised by Python when attempting item assignment.
    """
    try:
        # Tuples do not support item assignment; Python raises TypeError here.
        point[0] = 0.0  # type: ignore[index]
    except TypeError as err:
        return str(err)
    return "Unexpectedly mutated tuple"


if __name__ == "__main__":
    route: list[Coordinate] = [
        (13.08, 80.27),
        (13.00, 80.20),
        (12.97, 80.22),
    ]
    start_point, end_point, bbox = analyze_route(route)
    print(f"start = {start_point}")
    print(f"end = {end_point}")
    print(f"bounding_box = {bbox}")
    print(f"immutability check (TypeError): {demonstrate_immutability(start_point)}")
