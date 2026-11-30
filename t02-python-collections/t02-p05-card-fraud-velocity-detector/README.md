# Card Fraud Velocity Detector

## Problem Overview

Payment processors monitor incoming card authorizations in real time to catch rapid transaction bursts and suspicious multi-device switching before fraud escalates.

This package implements a sliding-window fraud monitor that evaluates transaction tuples `(tx_id, card_id, device_id, timestamp_seconds)` in chronological order and triggers each rule at most once per card:

- `VELOCITY`: more than 3 transactions on the same card within 60 seconds.
- `DEVICE_HOPPING`: 3 or more distinct devices on the same card within 600 seconds (10 minutes).

## Approach

- Input records are sorted stably by timestamp so slightly out-of-order payment logs are handled cleanly.
- Each card maintains two `collections.deque` sliding windows: one for 60-second velocity timestamps and one for 10-minute `(timestamp, device_id)` pairs.
- Expired records are removed from the front in O(1) amortized time with `deque.popleft()`.
- Distinct devices in the active 10-minute window are counted via a set comprehension, and a per-card `set[str]` prevents duplicate alerts for the same rule.

## Sample Usage

```python
from fraud_detector import flag_suspicious_transactions

stream = [
    ("TX-901", "CARD-A1", "DEV-IOS-1", 5),
    ("TX-902", "CARD-A1", "DEV-IOS-1", 18),
    ("TX-903", "CARD-A1", "DEV-IOS-1", 31),
    ("TX-904", "CARD-A1", "DEV-IOS-1", 49),
    ("TX-906", "CARD-B7", "DEV-WEB-1", 120),
    ("TX-907", "CARD-B7", "DEV-AND-2", 260),
    ("TX-908", "CARD-B7", "DEV-POS-9", 410),
]

alerts = flag_suspicious_transactions(stream)
# [('TX-904', 'VELOCITY'), ('TX-908', 'DEVICE_HOPPING')]
```

## Running the Demo

```powershell
python t02-p05-card-fraud-velocity-detector/src/fraud_detector/detector.py
```
