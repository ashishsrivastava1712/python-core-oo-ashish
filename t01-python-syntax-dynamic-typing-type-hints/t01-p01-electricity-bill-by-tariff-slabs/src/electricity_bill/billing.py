"""Electricity Bill by Tariff Slabs (Topic 1.1 - Easy).

Problem:
    Calculate a monthly household electricity bill from the total units
    consumed using progressive tariff slabs plus a fixed meter charge:
      - First 100 units (0 to 100): free (Rs. 0.00/unit)
      - Next 100 units (101 to 200): Rs. 2.50/unit
      - Above 200 units (201+): Rs. 4.00/unit
      - Fixed monthly charge: Rs. 50.00
    Negative unit readings must be rejected.

Approach:
    1. Validate that ``units`` is a non-negative integer.
    2. Use plain ``if / elif / else`` branches to compute the slab-wise
       energy charge.
    3. Add the fixed Rs. 50.00 charge to get the total payable amount.
    4. Format the itemized bill to two decimal places using f-strings.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

# Fixed monthly meter charge in rupees.
FIXED_CHARGE: float = 50.0


def calculate_bill(units: int) -> tuple[float, float, float]:
    """Compute energy charge, fixed charge, and total payable amount.

    Args:
        units: Total electricity units consumed (must be >= 0).

    Returns:
        A tuple ``(energy_charge, fixed_charge, total_payable)`` in rupees.

    Raises:
        ValueError: If ``units`` is negative.
    """
    # Reject negative meter readings immediately.
    if units < 0:
        raise ValueError(f"Units consumed cannot be negative, got {units}.")

    # Apply progressive tariff slabs using simple if / elif / else checks.
    if units <= 100:
        # First 100 units are completely free.
        energy_charge = 0.0
    elif units <= 200:
        # Only the units above 100 are billed at Rs. 2.50 per unit.
        energy_charge = (units - 100) * 2.50
    else:
        # Units 101..200 cost Rs. 2.50 each, and units above 200 cost Rs. 4.00 each.
        energy_charge = (100 * 2.50) + ((units - 200) * 4.00)

    # Combine energy charge and fixed meter charge for the final bill.
    total_payable = energy_charge + FIXED_CHARGE
    return energy_charge, FIXED_CHARGE, total_payable


def format_bill(units: int) -> str:
    """Build a formatted four-line electricity bill statement.

    Args:
        units: Total electricity units consumed (must be >= 0).

    Returns:
        Multi-line string showing units, energy charge, fixed charge, and total.
    """
    energy_charge, fixed_charge, total_payable = calculate_bill(units)

    # Format every rupee value to exactly two decimal places.
    return (
        f"Units: {units}\n"
        f"Energy charge: {energy_charge:.2f}\n"
        f"Fixed charge: {fixed_charge:.2f}\n"
        f"Total payable: {total_payable:.2f}"
    )


if __name__ == "__main__":
    # Read units from the user and handle invalid or negative entries cleanly.
    try:
        consumed_units = int(input("Units consumed: "))
        print(format_bill(consumed_units))
    except ValueError as err:
        print(f"Error: {err}")
