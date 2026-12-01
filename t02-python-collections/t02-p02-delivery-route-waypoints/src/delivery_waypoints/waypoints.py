"""Delivery Route Waypoints Analyzer.

Processes food-delivery route coordinates stored as immutable (latitude,
longitude) tuples. Unpacks origin and destination waypoints, derives the
bounding box enclosing all route stops, and verifies that tuples reject
in-place element reassignment with a TypeError.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any, TypedDict

GeoPoint = tuple[float, float]
GeoBounds = tuple[float, float, float, float]


class RouteReport(TypedDict):
    """Summary of route endpoints and enclosing geographic bounds."""

    origin: GeoPoint
    destination: GeoPoint
    bounds: GeoBounds


def compute_bounding_box(stops: Sequence[GeoPoint]) -> GeoBounds:
    """Compute (min_lat, max_lat, min_lon, max_lon) across all route waypoints.

    Args:
        stops: Non-empty sequence of (latitude, longitude) coordinate tuples.

    Returns:
        A 4-tuple ordered as (min_lat, max_lat, min_lon, max_lon).

    Raises:
        ValueError: If stops is empty.
    """
    if not stops:
        raise ValueError("At least one waypoint is required to compute bounds.")

    # Separate latitudes and longitudes via comprehensions for min/max scans.
    latitudes = [lat for lat, _ in stops]
    longitudes = [lon for _, lon in stops]

    return (min(latitudes), max(latitudes), min(longitudes), max(longitudes))


def inspect_delivery_route(stops: Sequence[GeoPoint]) -> RouteReport:
    """Unpack route start/end coordinates and derive the route bounding box.

    Args:
        stops: Non-empty sequence of (latitude, longitude) tuples.

    Returns:
        A RouteReport containing origin, destination, and bounds.

    Raises:
        ValueError: If no route stops are provided.
    """
    if not stops:
        raise ValueError("Delivery route must contain at least one waypoint.")

    # Handle single-stop routes and multi-stop routes with tuple unpacking.
    if len(stops) == 1:
        origin = destination = stops[0]
    else:
        origin, *_, destination = stops

    bounds = compute_bounding_box(stops)
    return {
        "origin": origin,
        "destination": destination,
        "bounds": bounds,
    }


def verify_tuple_immutability(waypoint: GeoPoint) -> str:
    """Attempt to mutate a coordinate tuple and confirm TypeError is raised.

    Args:
        waypoint: An immutable (latitude, longitude) tuple.

    Returns:
        A status message confirming tuple immutability.
    """
    # Use an untyped view so static type checkers allow demonstrating runtime behavior.
    mutable_attempt: Any = waypoint
    try:
        mutable_attempt[0] = 0.0
    except TypeError:
        return "TypeError caught as expected: coordinate tuples are immutable."

    return "Unexpected mutation succeeded."


def _run_demo() -> None:
    """Run a demonstration using sample Bengaluru delivery stops."""
    route_stops: list[GeoPoint] = [
        (12.9716, 77.5946),
        (12.9352, 77.6245),
        (13.0358, 77.5970),
        (12.9141, 77.6412),
    ]

    report = inspect_delivery_route(route_stops)
    immutability_note = verify_tuple_immutability(report["origin"])

    print(f"Origin      : {report['origin']}")
    print(f"Destination : {report['destination']}")
    print(f"Bounds      : {report['bounds']}")
    print(f"Immutability: {immutability_note}")


if __name__ == "__main__":
    _run_demo()
