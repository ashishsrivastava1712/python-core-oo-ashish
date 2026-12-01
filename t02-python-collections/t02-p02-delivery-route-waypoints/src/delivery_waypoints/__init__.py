"""Delivery Route Waypoints package.

Exposes immutable coordinate route inspection utilities for unpacking start and
end waypoints, calculating geographical bounding boxes, and verifying tuple
immutability.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from delivery_waypoints.waypoints import (
    GeoBounds,
    GeoPoint,
    RouteReport,
    compute_bounding_box,
    inspect_delivery_route,
    verify_tuple_immutability,
)

__all__ = [
    "GeoBounds",
    "GeoPoint",
    "RouteReport",
    "compute_bounding_box",
    "inspect_delivery_route",
    "verify_tuple_immutability",
]
