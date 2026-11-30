"""Card Fraud Velocity Detector (Topic 2.5 - Hard).

Problem:
    Scan a stream of card payment transactions formatted as
    ``(txn_id, card, device, timestamp_seconds)`` and flag two fraud rules
    per card using sliding time windows backed by ``collections.deque``:
      1. ``VELOCITY``: more than 3 transactions on the same card within
         60 seconds (``ts - old_ts <= 60``).
      2. ``DEVICE_HOPPING``: 3 or more distinct devices used on the same
         card within 10 minutes (600 seconds).
    Emit each alert on the first transaction that breaks that rule per card.

Approach:
    1. Sort transactions chronologically by timestamp so out-of-order streams
       are evaluated accurately.
    2. Maintain two per-card deques: one for 60-second timestamps and one for
       600-second ``(timestamp, device)`` pairs.
    3. On each transaction, evict expired entries from the left of each deque
       in ``O(1)`` amortized time using ``popleft()``.
    4. Check both rule thresholds and record each rule at most once per card.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from collections import deque

Transaction = tuple[str, str, str, int]
Alert = tuple[str, str]


def detect_fraud(transactions: list[Transaction]) -> list[Alert]:
    """Detect velocity and device-hopping fraud across card transactions.

    Args:
        transactions: List of ``(txn_id, card, device, timestamp_seconds)``
            tuples.

    Returns:
        List of ``(txn_id, rule_name)`` alerts in detection order.
    """
    # Process transactions in chronological order (Timsort keeps original order on ties).
    ordered = sorted(transactions, key=lambda txn: txn[3])

    # Per-card sliding windows and already-fired rule sets.
    velocity_windows: dict[str, deque[int]] = {}
    device_windows: dict[str, deque[tuple[int, str]]] = {}
    fired_rules: dict[str, set[str]] = {}
    alerts: list[Alert] = []

    for txn_id, card, device, ts in ordered:
        # Lazily create per-card deques and alert trackers.
        times = velocity_windows.setdefault(card, deque())
        devices = device_windows.setdefault(card, deque())
        seen = fired_rules.setdefault(card, set())

        # Rule 1: VELOCITY (> 3 transactions within 60 seconds).
        # Drop timestamps strictly older than 60 seconds from the left in O(1).
        while times and ts - times[0] > 60:
            times.popleft()
        times.append(ts)

        if len(times) > 3 and "VELOCITY" not in seen:
            alerts.append((txn_id, "VELOCITY"))
            seen.add("VELOCITY")

        # Rule 2: DEVICE_HOPPING (>= 3 distinct devices within 600 seconds).
        # Drop device records strictly older than 600 seconds from the left.
        while devices and ts - devices[0][0] > 600:
            devices.popleft()
        devices.append((ts, device))

        distinct_devices = {dev for _, dev in devices}
        if len(distinct_devices) >= 3 and "DEVICE_HOPPING" not in seen:
            alerts.append((txn_id, "DEVICE_HOPPING"))
            seen.add("DEVICE_HOPPING")

    return alerts


if __name__ == "__main__":
    sample_txns: list[Transaction] = [
        ("T1", "C1", "D1", 10),
        ("T2", "C1", "D1", 20),
        ("T3", "C1", "D1", 35),
        ("T4", "C1", "D1", 50),    # 4th txn within 60s -> VELOCITY
        ("T5", "C2", "D1", 100),
        ("T6", "C2", "D2", 250),
        ("T7", "C2", "D3", 400),   # 3rd distinct device within 600s -> DEVICE_HOPPING
    ]
    print(detect_fraud(sample_txns))
