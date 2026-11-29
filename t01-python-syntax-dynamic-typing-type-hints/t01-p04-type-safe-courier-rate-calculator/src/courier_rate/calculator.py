"""Type-Safe Courier Rate Calculator (Topic 1.4 - Intermediate).

Problem:
    Compute parcel shipping costs using ``typing.Literal`` type hints and
    exact ``Decimal`` arithmetic:
      - ``standard``: Rs. 40 base + Rs. 12 per kg
      - ``express``: Rs. 90 base + Rs. 20 per kg
      - ``national`` zone multiplies the subtotal by 1.5 (``local`` is 1.0)
      - ``insured=True`` adds a 2% insurance surcharge (multiplies by 1.02)

Approach:
    1. Validate ``weight_kg`` (non-negative finite number), ``service``,
       and ``zone`` at runtime so bad inputs raise ``ValueError``.
    2. Compute the base + per-kg charge using ``Decimal`` for exact money math.
    3. Apply the national zone multiplier and optional 2% insurance surcharge.
    4. Quantize the result to two decimal places with ``ROUND_HALF_UP``.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

import math
from decimal import Decimal, ROUND_HALF_UP
from typing import Literal

TWO_PLACES = Decimal("0.01")


def ship_cost(
    service: Literal["standard", "express"],
    weight_kg: float,
    zone: Literal["local", "national"],
    insured: bool = False,
) -> Decimal:
    """Calculate the total courier shipping cost rounded to 2 decimal places.

    Args:
        service: Delivery tier, either ``"standard"`` or ``"express"``.
        weight_kg: Parcel weight in kilograms (must be >= 0).
        zone: Delivery zone, either ``"local"`` or ``"national"``.
        insured: Whether to include a 2% insurance surcharge (default False).

    Returns:
        Total shipping cost as a 2-decimal ``Decimal``.

    Raises:
        ValueError: If ``weight_kg`` is negative/non-finite or ``service`` /
            ``zone`` is not an allowed value.
    """
    # Validate weight at runtime (reject booleans, negatives, NaN, inf).
    if isinstance(weight_kg, bool) or not math.isfinite(weight_kg) or weight_kg < 0:
        raise ValueError(f"weight_kg must be a non-negative number, got {weight_kg}.")

    # Convert weight to Decimal via str() so floats like 2.5 stay exact.
    weight = Decimal(str(weight_kg))

    # Step 1: Select base fee and per-kg rate based on service tier.
    if service == "standard":
        cost = Decimal("40") + Decimal("12") * weight
    elif service == "express":
        cost = Decimal("90") + Decimal("20") * weight
    else:
        raise ValueError(f"Invalid service {service!r}; expected 'standard' or 'express'.")

    # Step 2: Apply the zone multiplier (national shipments cost 1.5x).
    if zone == "national":
        cost *= Decimal("1.5")
    elif zone != "local":
        raise ValueError(f"Invalid zone {zone!r}; expected 'local' or 'national'.")

    # Step 3: Add 2% insurance surcharge when requested.
    if insured:
        cost *= Decimal("1.02")

    # Step 4: Round to standard 2-decimal currency precision.
    return cost.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


if __name__ == "__main__":
    # Sample calculation: express, 2.5 kg, national, insured -> Decimal('214.20').
    result = ship_cost("express", 2.5, "national", insured=True)
    print(repr(result))
