"""Type-Safe Courier Rate Calculator.

Calculates parcel shipping charges based on service tier, package weight,
delivery zone, and optional transit insurance. Uses Literal annotations for
static safety alongside runtime validation and Decimal pricing arithmetic.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Literal, TypeAlias, cast

ServiceTier: TypeAlias = Literal["standard", "express"]
DeliveryZone: TypeAlias = Literal["local", "national"]

# Base fare and per-kilogram rate table keyed by service tier.
SERVICE_RATES: dict[ServiceTier, tuple[Decimal, Decimal]] = {
    "standard": (Decimal("40"), Decimal("12")),
    "express": (Decimal("90"), Decimal("20")),
}

# Zone multipliers and insurance surcharge factor.
ZONE_MULTIPLIERS: dict[DeliveryZone, Decimal] = {
    "local": Decimal("1.0"),
    "national": Decimal("1.5"),
}
INSURANCE_MULTIPLIER: Decimal = Decimal("1.02")
CENT_STEP: Decimal = Decimal("0.01")


def _coerce_weight(weight_kg: Decimal | int | float) -> Decimal:
    """Validate and convert package weight into a positive finite Decimal."""
    if isinstance(weight_kg, bool):
        raise TypeError("Package weight cannot be a boolean.")
    if isinstance(weight_kg, Decimal):
        weight_dec = weight_kg
    elif isinstance(weight_kg, (int, float)):
        weight_dec = Decimal(str(weight_kg))
    else:
        raise TypeError("Package weight must be a numeric value.")

    if not weight_dec.is_finite() or weight_dec <= Decimal("0"):
        raise ValueError("Package weight must be a positive finite number.")
    return weight_dec


def estimate_courier_charge(
    service: ServiceTier,
    weight_kg: Decimal | int | float,
    zone: DeliveryZone,
    insured: bool = False,
) -> Decimal:
    """Compute the final courier delivery charge rounded to two decimal places.

    Args:
        service: Delivery speed tier ("standard" or "express").
        weight_kg: Parcel weight in kilograms (must be strictly positive).
        zone: Delivery zone ("local" or "national").
        insured: Whether to add the 2% transit insurance surcharge.

    Returns:
        Total shipment cost as a two-decimal Decimal.

    Raises:
        TypeError: If weight_kg or insured has an incompatible type.
        ValueError: If service, zone, or weight_kg is invalid.
    """
    if service not in SERVICE_RATES:
        raise ValueError(
            f"Unsupported service tier {service!r}; expected 'standard' or 'express'."
        )
    if zone not in ZONE_MULTIPLIERS:
        raise ValueError(
            f"Unsupported delivery zone {zone!r}; expected 'local' or 'national'."
        )
    if not isinstance(insured, bool):
        raise TypeError("The insured flag must be a boolean.")

    weight_dec = _coerce_weight(weight_kg)
    base_fee, per_kg_rate = SERVICE_RATES[service]

    # Step 1: Compute base service charge from flat fee and weight component.
    subtotal = base_fee + (per_kg_rate * weight_dec)

    # Step 2: Apply zone multiplier (1.0x for local, 1.5x for national).
    zone_adjusted = subtotal * ZONE_MULTIPLIERS[zone]

    # Step 3: Add optional 2% insurance surcharge when requested.
    final_amount = zone_adjusted * INSURANCE_MULTIPLIER if insured else zone_adjusted

    return final_amount.quantize(CENT_STEP, rounding=ROUND_HALF_UP)


def parse_yes_no(response: str) -> bool:
    """Parse a yes/no console response into a boolean flag."""
    normalized = response.strip().lower()
    if normalized in {"y", "yes"}:
        return True
    if normalized in {"n", "no"}:
        return False
    raise ValueError(f"Expected 'yes' or 'no', received {response!r}.")


def run_rate_calculator_cli() -> None:
    """Prompt for shipment attributes and print the calculated courier charge."""
    try:
        raw_service = input("Service tier (standard/express): ").strip().lower()
        if raw_service not in SERVICE_RATES:
            raise ValueError("Service tier must be 'standard' or 'express'.")

        raw_weight = input("Package weight (kg): ").strip()
        try:
            weight = Decimal(raw_weight)
        except InvalidOperation as exc:
            raise ValueError(f"Invalid weight value: {raw_weight!r}") from exc

        raw_zone = input("Delivery zone (local/national): ").strip().lower()
        if raw_zone not in ZONE_MULTIPLIERS:
            raise ValueError("Delivery zone must be 'local' or 'national'.")

        raw_insured = input("Add transit insurance? (yes/no): ")
        insured = parse_yes_no(raw_insured)

        charge = estimate_courier_charge(
            service=cast(ServiceTier, raw_service),
            weight_kg=weight,
            zone=cast(DeliveryZone, raw_zone),
            insured=insured,
        )
    except (TypeError, ValueError) as exc:
        print(f"Input error: {exc}")
        return

    print(f"Courier cost: {charge:.2f}")


if __name__ == "__main__":
    run_rate_calculator_cli()
