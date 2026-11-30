"""Vendor Price Normalization Package.

Exposes utilities for coercing mixed-type vendor pricing feeds into
standardized two-decimal Decimal values or None for missing entries.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

from vendor_price.normalize import (
    RawPriceInput,
    normalize_price_feed,
    parse_vendor_price,
)

__all__ = [
    "RawPriceInput",
    "normalize_price_feed",
    "parse_vendor_price",
]
