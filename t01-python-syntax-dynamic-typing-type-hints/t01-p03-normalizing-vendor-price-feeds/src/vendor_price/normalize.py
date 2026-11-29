"""Normalizing Vendor Price Feeds (Topic 1.3 - Intermediate).

Problem:
    External supplier price feeds contain mixed types: ints, floats,
    comma-formatted or whitespace-padded strings, and missing (``None``)
    values. Normalize each raw value into an exact 2-decimal ``Decimal``
    (or ``None`` when missing) while rejecting unsupported types like ``bool``.

Approach:
    1. Return ``None`` immediately when the input is ``None``.
    2. Explicitly reject ``bool`` before checking ``int`` (since ``bool``
       subclasses ``int`` in Python) and reject any other unsupported type
       with ``TypeError``.
    3. Convert ``int`` directly, ``float`` via ``str()`` (to avoid binary
       floating-point precision noise), and ``str`` after stripping spaces
       and removing commas.
    4. Quantize the ``Decimal`` to two decimal places using ``ROUND_HALF_UP``.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

import math
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

TWO_PLACES = Decimal("0.01")


def normalize_price(value: int | float | str | None) -> Decimal | None:
    """Normalize a raw vendor price into a 2-decimal ``Decimal`` or ``None``.

    Args:
        value: Raw price entry as ``int``, ``float``, ``str``, or ``None``.

    Returns:
        A ``Decimal`` rounded to 2 decimal places, or ``None`` if ``value``
        is ``None``.

    Raises:
        TypeError: If ``value`` is a ``bool`` or not ``int | float | str | None``.
        ValueError: If a float is NaN/infinite or a string cannot be parsed as
            a valid decimal number.
    """
    # Missing prices stay None so downstream code can tell them apart from 0.00.
    if value is None:
        return None

    # Check bool BEFORE int because isinstance(True, int) is True in Python.
    if isinstance(value, bool):
        raise TypeError("Boolean values are not valid prices.")

    if isinstance(value, int):
        raw_decimal = Decimal(value)
    elif isinstance(value, float):
        # Reject NaN and +/-infinity before converting via str().
        if not math.isfinite(value):
            raise ValueError(f"Float price must be finite, got {value}.")
        raw_decimal = Decimal(str(value))
    elif isinstance(value, str):
        # Remove surrounding spaces and thousand-separator commas.
        cleaned = value.strip().replace(",", "")
        if not cleaned:
            raise ValueError("Price string cannot be empty.")
        try:
            raw_decimal = Decimal(cleaned)
        except InvalidOperation as err:
            raise ValueError(f"Invalid price string: {value!r}") from err
    else:
        raise TypeError(
            f"Expected int, float, str, or None, got {type(value).__name__}."
        )

    # Quantize to exactly two decimal places using standard commercial rounding.
    return raw_decimal.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def normalize_prices(
    values: list[int | float | str | None],
) -> list[Decimal | None]:
    """Normalize a list of raw vendor prices.

    Args:
        values: List of raw vendor price entries.

    Returns:
        List of normalized 2-decimal ``Decimal`` values (or ``None``).
    """
    return [normalize_price(item) for item in values]


if __name__ == "__main__":
    sample_feed: list[int | float | str | None] = [
        499,
        499.5,
        "1,299.00",
        " 79 ",
        None,
    ]
    print(normalize_prices(sample_feed))
