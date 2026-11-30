# Topic 2 - Python Collections

**Author:** Ashish Srivastava  
**Python Version:** 3.11+

## Overview

This topic explores Python's core collection data structures—lists, tuples, dictionaries, sets, and `collections.deque`—through five practical industry scenarios covering queue workflows, immutable spatial records, inventory aggregation, social graph recommendations, and sliding-window fraud detection.

## Problem Index

| ID | Package Directory | Problem Title | Core Data Structures & Concepts |
|---|---|---|---|
| P01 | `t02-p01-hospital-opd-queue-manager` | Hospital OPD Queue Manager | `list`, `append`, `insert`, `pop`, `remove`, complexity trade-offs |
| P02 | `t02-p02-delivery-route-waypoints` | Delivery Route Waypoints | `tuple`, extended unpacking, `min`/`max`, immutability checks |
| P03 | `t02-p03-multi-warehouse-stock-consolidation` | Multi-Warehouse Stock Consolidation | `dict`, non-mutating copy, `dict.get()`, filtering, `sorted()` |
| P04 | `t02-p04-social-network-follow-suggestions` | Social Network Follow Suggestions | `dict[str, set[str]]`, set lookups, custom multi-key sorting |
| P05 | `t02-p05-card-fraud-velocity-detector` | Card Fraud Velocity Detector | `collections.deque`, sliding windows, `set`, chronological sorting |

## Problem Summaries

### P01 - Hospital OPD Queue Manager
Processes outpatient desk events (`register`, `emergency`, `cancel`, `next`) using a Python list to track served and waiting patients, highlighting front-removal time complexity compared with `deque`.

```powershell
python t02-p01-hospital-opd-queue-manager/src/hospital_queue/queue_manager.py
```

### P02 - Delivery Route Waypoints
Stores delivery coordinates as immutable `(latitude, longitude)` tuples, unpacks route origin and destination, calculates the enclosing `(min_lat, max_lat, min_lon, max_lon)` bounding box, and verifies tuple immutability at runtime.

```powershell
python t02-p02-delivery-route-waypoints/src/delivery_waypoints/waypoints.py
```

### P03 - Multi-Warehouse Stock Consolidation
Merges SKU counts from two regional warehouses without mutating source dictionaries, sums overlapping items using `dict.get()`, and outputs a sorted list of SKUs at or below the reorder threshold.

```powershell
python t02-p03-multi-warehouse-stock-consolidation/src/stock_consolidation/inventory.py
```

### P04 - Social Network Follow Suggestions
Traverses a dictionary-of-sets follow graph to tally second-degree candidate connections, excludes the user and existing followees, and ranks recommendations by descending mutual count with alphabetical tie-breaking.

```powershell
python t02-p04-social-network-follow-suggestions/src/follow_suggestions/suggestions.py
```

### P05 - Card Fraud Velocity Detector
Sorts payment streams chronologically and maintains per-card `deque` sliding windows to flag high-velocity bursts (> 3 transactions within 60 seconds) and multi-device hopping (>= 3 distinct devices within 10 minutes), emitting each alert at most once per card.

```powershell
python t02-p05-card-fraud-velocity-detector/src/fraud_detector/detector.py
```
