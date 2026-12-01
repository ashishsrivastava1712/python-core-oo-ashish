"""Card Fraud Velocity Detector package.

Exposes sliding-window transaction monitoring routines and type definitions for
detecting high-velocity card bursts and rapid multi-device switching.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from fraud_detector.detector import (
    DEVICE_HOP_THRESHOLD,
    DEVICE_WINDOW_SECONDS,
    VELOCITY_MAX_TRANSACTIONS,
    VELOCITY_WINDOW_SECONDS,
    FraudAlert,
    TransactionRecord,
    flag_suspicious_transactions,
)

__all__ = [
    "DEVICE_HOP_THRESHOLD",
    "DEVICE_WINDOW_SECONDS",
    "VELOCITY_MAX_TRANSACTIONS",
    "VELOCITY_WINDOW_SECONDS",
    "FraudAlert",
    "TransactionRecord",
    "flag_suspicious_transactions",
]
