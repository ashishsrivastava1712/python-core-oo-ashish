"""Electricity Bill Calculator by Tariff Slabs.

Calculates monthly household electricity bills using progressive unit slabs
and a fixed monthly meter charge. Validates that unit consumption is a
non-negative integer and formats all monetary amounts to two decimal places
using Decimal arithmetic.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

# Tariff thresholds and unit pricing constants expressed in INR.
FREE_SLAB_LIMIT: int = 100
MID_SLAB_LIMIT: int = 200
MID_SLAB_RATE: Decimal = Decimal("2.50")
HIGH_SLAB_RATE: Decimal = Decimal("4.00")
FIXED_MONTHLY_FEE: Decimal = Decimal("50.00")
CURRENCY_STEP: Decimal = Decimal("0.01")


@dataclass(frozen=True)
class ElectricityStatement:
    """Immutable breakdown of a household electricity bill."""

    units_consumed: int
    energy_charge: Decimal
    fixed_charge: Decimal
    total_payable: Decimal


def _quantize_amount(amount: Decimal) -> Decimal:
    """Round a monetary Decimal value to two decimal places."""
    return amount.quantize(CURRENCY_STEP, rounding=ROUND_HALF_UP)


def compute_energy_charge(units_consumed: int) -> Decimal:
    """Calculate the slab-based energy charge for the given unit count.

    Args:
        units_consumed: Total electricity units consumed in the billing cycle.

    Returns:
        Energy charge rounded to two decimal places.

    Raises:
        TypeError: If units_consumed is a boolean or non-integer.
        ValueError: If units_consumed is negative.
    """
    # Reject booleans explicitly because bool is a subclass of int in Python.
    if isinstance(units_consumed, bool) or not isinstance(units_consumed, int):
        raise TypeError("Consumed units must be an integer value.")
    if units_consumed < 0:
        raise ValueError("Consumed units cannot be negative.")

    # Apply progressive tariff slabs using explicit branching.
    if units_consumed <= FREE_SLAB_LIMIT:
        raw_charge = Decimal("0.00")
    elif units_consumed <= MID_SLAB_LIMIT:
        mid_slab_units = units_consumed - FREE_SLAB_LIMIT
        raw_charge = Decimal(mid_slab_units) * MID_SLAB_RATE
    else:
        mid_slab_cost = Decimal(MID_SLAB_LIMIT - FREE_SLAB_LIMIT) * MID_SLAB_RATE
        high_slab_units = units_consumed - MID_SLAB_LIMIT
        raw_charge = mid_slab_cost + (Decimal(high_slab_units) * HIGH_SLAB_RATE)

    return _quantize_amount(raw_charge)


def generate_electricity_bill(units_consumed: int) -> ElectricityStatement:
    """Build a complete electricity statement including the fixed monthly charge.

    Args:
        units_consumed: Total units consumed during the billing month.

    Returns:
        An ElectricityStatement holding itemized and total payable amounts.
    """
    energy_charge = compute_energy_charge(units_consumed)
    fixed_charge = _quantize_amount(FIXED_MONTHLY_FEE)
    total_payable = _quantize_amount(energy_charge + fixed_charge)

    return ElectricityStatement(
        units_consumed=units_consumed,
        energy_charge=energy_charge,
        fixed_charge=fixed_charge,
        total_payable=total_payable,
    )


def format_bill_summary(statement: ElectricityStatement) -> str:
    """Format an ElectricityStatement into a readable multi-line receipt.

    Args:
        statement: Computed electricity billing statement.

    Returns:
        Formatted bill text with aligned numeric outputs.
    """
    return "\n".join(
        [
            f"Units consumed : {statement.units_consumed}",
            f"Energy charge  : {statement.energy_charge:.2f}",
            f"Fixed charge   : {statement.fixed_charge:.2f}",
            f"Total payable  : {statement.total_payable:.2f}",
        ]
    )


def run_billing_cli() -> None:
    """Prompt the user for unit consumption and display the computed bill."""
    raw_entry = input("Enter electricity units consumed: ").strip()
    try:
        parsed_units = int(raw_entry)
        statement = generate_electricity_bill(parsed_units)
    except ValueError as exc:
        print(f"Input error: {exc}")
        return

    print()
    print(format_bill_summary(statement))


if __name__ == "__main__":
    run_billing_cli()
