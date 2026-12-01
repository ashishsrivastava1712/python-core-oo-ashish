"""Card Fraud Velocity Detector.

Monitors card payment streams using per-card sliding time windows backed by
collections.deque. Flags two fraud patterns in chronological order:
  1. VELOCITY: more than 3 transactions on the same card within 60 seconds.
  2. DEVICE_HOPPING: 3 or more distinct devices used on the same card within
     600 seconds (10 minutes).
Each rule is emitted at most once per card on the transaction that first trips
the threshold.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from collections import deque
from collections.abc import Sequence

TransactionRecord = tuple[str, str, str, int]
FraudAlert = tuple[str, str]

VELOCITY_WINDOW_SECONDS = 60
VELOCITY_MAX_TRANSACTIONS = 3
DEVICE_WINDOW_SECONDS = 600
DEVICE_HOP_THRESHOLD = 3


def _evict_stale_timestamps(window: deque[int], current_ts: int, span: int) -> None:
    """Drop timestamps from the left of a deque that fall outside the time span."""
    # Keep timestamps within [current_ts - span, current_ts] inclusive.
    cutoff = current_ts - span
    while window and window[0] < cutoff:
        window.popleft()


def _evict_stale_devices(
    window: deque[tuple[int, str]],
    current_ts: int,
    span: int,
) -> None:
    """Drop (timestamp, device_id) pairs older than the active device window."""
    cutoff = current_ts - span
    while window and window[0][0] < cutoff:
        window.popleft()


def flag_suspicious_transactions(
    records: Sequence[TransactionRecord],
) -> list[FraudAlert]:
    """Evaluate card transactions chronologically and return triggered fraud alerts.

    Input transactions are sorted stably by their timestamp before evaluation so
    out-of-order streams are processed accurately. Each fraud rule emits only
    its first alert per card.

    Args:
        records: Sequence of (tx_id, card_id, device_id, timestamp_seconds).

    Returns:
        Ordered list of (tx_id, rule_name) fraud alerts.
    """
    # Sort chronologically; Timsort preserves original ordering for identical timestamps.
    ordered_records = sorted(records, key=lambda rec: rec[3])

    velocity_windows: dict[str, deque[int]] = {}
    device_windows: dict[str, deque[tuple[int, str]]] = {}
    triggered_rules: dict[str, set[str]] = {}
    alerts: list[FraudAlert] = []

    for tx_id, card_id, device_id, timestamp in ordered_records:
        # Lazily initialize sliding windows and alert state for newly seen cards.
        card_velocity = velocity_windows.setdefault(card_id, deque())
        card_devices = device_windows.setdefault(card_id, deque())
        seen_rules = triggered_rules.setdefault(card_id, set())

        # Rule 1: VELOCITY (> 3 transactions within 60 seconds).
        _evict_stale_timestamps(card_velocity, timestamp, VELOCITY_WINDOW_SECONDS)
        card_velocity.append(timestamp)
        if (
            len(card_velocity) > VELOCITY_MAX_TRANSACTIONS
            and "VELOCITY" not in seen_rules
        ):
            alerts.append((tx_id, "VELOCITY"))
            seen_rules.add("VELOCITY")

        # Rule 2: DEVICE_HOPPING (>= 3 distinct devices within 600 seconds).
        _evict_stale_devices(card_devices, timestamp, DEVICE_WINDOW_SECONDS)
        card_devices.append((timestamp, device_id))
        distinct_devices = {dev_id for _, dev_id in card_devices}
        if (
            len(distinct_devices) >= DEVICE_HOP_THRESHOLD
            and "DEVICE_HOPPING" not in seen_rules
        ):
            alerts.append((tx_id, "DEVICE_HOPPING"))
            seen_rules.add("DEVICE_HOPPING")

    return alerts


def _run_demo() -> None:
    """Demonstrate sliding-window fraud detection on sample payment records."""
    payment_stream: list[TransactionRecord] = [
        ("TX-901", "CARD-A1", "DEV-IOS-1", 5),
        ("TX-902", "CARD-A1", "DEV-IOS-1", 18),
        ("TX-903", "CARD-A1", "DEV-IOS-1", 31),
        ("TX-904", "CARD-A1", "DEV-IOS-1", 49),
        ("TX-905", "CARD-A1", "DEV-IOS-1", 55),
        ("TX-906", "CARD-B7", "DEV-WEB-1", 120),
        ("TX-907", "CARD-B7", "DEV-AND-2", 260),
        ("TX-908", "CARD-B7", "DEV-POS-9", 410),
        ("TX-909", "CARD-B7", "DEV-WEB-4", 490),
    ]

    detected_alerts = flag_suspicious_transactions(payment_stream)
    print(f"Fraud alerts: {detected_alerts}")


if __name__ == "__main__":
    _run_demo()
