"""Vendor Price Feed Normalizer.

Converts heterogeneous vendor price values arriving as integers, floats,
formatted strings, Decimal instances, or None into consistent two-decimal
Decimal figures. Raises explicit errors for unsupported types or malformed
numeric strings.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import TypeAlias

RawPriceInput: TypeAlias = int | float | str | Decimal | None
TWO_PLACES: Decimal = Decimal("0.01")


def parse_vendor_price(raw_price: RawPriceInput) -> Decimal | None:
    """Normalize a single vendor price into a two-decimal Decimal or None.

    Args:
        raw_price: Price received from an upstream vendor feed. Supported types
            are int, float, str, Decimal, and None.

    Returns:
        A Decimal quantized to two decimal places, or None when the price is missing.

    Raises:
        TypeError: If raw_price is a boolean or any unsupported type.
        ValueError: If a string cannot be parsed or a numeric value is non-finite.
    """
    if raw_price is None:
        return None

    # Reject bool explicitly because isinstance(True, int) evaluates to True.
    if isinstance(raw_price, bool):
        raise TypeError("Boolean values are not valid vendor prices.")

    parsed: Decimal
    if isinstance(raw_price, Decimal):
        if not raw_price.is_finite():
            raise ValueError("Decimal price must be finite.")
        parsed = raw_price
    elif isinstance(raw_price, int):
        parsed = Decimal(raw_price)
    elif isinstance(raw_price, float):
        if not math.isfinite(raw_price):
            raise ValueError("Float price must be finite.")
        # Convert via str() so binary float representation noise is avoided.
        parsed = Decimal(str(raw_price))
    elif isinstance(raw_price, str):
        # Remove thousands separators and surrounding or internal whitespace.
        sanitized = raw_price.replace(",", "").replace(" ", "").strip()
        if not sanitized:
            return None
        try:
            parsed = Decimal(sanitized)
        except InvalidOperation as exc:
            raise ValueError(f"Unparseable price string: {raw_price!r}") from exc
        if not parsed.is_finite():
            raise ValueError(f"Non-finite price string: {raw_price!r}")
    else:
        raise TypeError(
            f"Unsupported price type {type(raw_price).__name__!r}; "
            "expected int, float, str, Decimal, or None."
        )

    return parsed.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def normalize_price_feed(feed_items: Sequence[RawPriceInput]) -> list[Decimal | None]:
    """Normalize an entire sequence of raw vendor prices.

    Args:
        feed_items: Ordered collection of heterogeneous vendor prices.

    Returns:
        List of quantized Decimal values (or None for absent prices).
    """
    # Normalize each entry while preserving original feed order.
    return [parse_vendor_price(item) for item in feed_items]


def run_feed_demo() -> None:
    """Demonstrate price feed normalization on a sample batch of vendor inputs."""
    sample_feed: list[RawPriceInput] = [
        1250,
        89.75,
        " 3,450.5 ",
        " 199 ",
        None,
        "0.499",
    ]
    normalized_feed = normalize_price_feed(sample_feed)

    print("Normalized Vendor Price Feed:")
    for original, cleaned in zip(sample_feed, normalized_feed):
        print(f"  {original!r:<14} -> {cleaned!r}")


if __name__ == "__main__":
    run_feed_demo()
