# Delivery Route Waypoints

## Problem Overview

Delivery dispatch systems store GPS stops as `(latitude, longitude)` pairs that must remain safe from accidental in-place mutation. This package uses Python tuples to inspect a delivery route, unpack its starting and ending waypoints, compute the enclosing geographical bounding box, and demonstrate tuple immutability at runtime.

## Approach

- Each coordinate stop is typed as `tuple[float, float]`.
- Extended unpacking (`origin, *_, destination = stops`) extracts the first and last waypoints cleanly without manual index arithmetic.
- List comprehensions project latitudes and longitudes so `min()` and `max()` compute `(min_lat, max_lat, min_lon, max_lon)` in linear time.
- A runtime helper attempts index assignment inside a `try/except TypeError` block to verify that coordinate tuples cannot be modified in place.

## Sample Usage

```python
from delivery_waypoints import inspect_delivery_route, verify_tuple_immutability

stops = [
    (12.9716, 77.5946),
    (12.9352, 77.6245),
    (13.0358, 77.5970),
    (12.9141, 77.6412),
]

report = inspect_delivery_route(stops)
# report["origin"]      -> (12.9716, 77.5946)
# report["destination"] -> (12.9141, 77.6412)
# report["bounds"]      -> (12.9141, 13.0358, 77.5946, 77.6412)
print(verify_tuple_immutability(report["origin"]))
```

## Running the Demo

```powershell
python t02-p02-delivery-route-waypoints/src/delivery_waypoints/waypoints.py
```
