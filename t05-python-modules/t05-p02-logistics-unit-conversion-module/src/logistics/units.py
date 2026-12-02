"""Problem 5.2: Logistics Unit Conversion Module (Easy).

Problem:
    A logistics team needs a unit conversion module that can be imported
    silently by other Python code AND executed directly from the command line
    as ``python -m logistics.units 5 km`` without running CLI code on import.

Approach:
    1. Define conversion factor constants ``KM_TO_MILES`` and ``KG_TO_LB``.
    2. Provide pure helper functions ``km_to_miles`` and ``kg_to_lb``.
    3. Place CLI argument parsing inside ``main(argv)`` and call it only
       inside an ``if __name__ == "__main__":`` guard.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

import sys

# Standard conversion constants used across logistics calculations.
KM_TO_MILES: float = 0.621371
KG_TO_LB: float = 2.20462


def km_to_miles(km: float) -> float:
    """Convert distance from kilometers to miles.

    Args:
        km: Distance in kilometers.

    Returns:
        Equivalent distance in miles.
    """
    return km * KM_TO_MILES


def kg_to_lb(kg: float) -> float:
    """Convert weight from kilograms to pounds.

    Args:
        kg: Weight in kilograms.

    Returns:
        Equivalent weight in pounds.
    """
    return kg * KG_TO_LB


def main(argv: list[str] | None = None) -> None:
    """Parse CLI arguments and print the converted measurement.

    Args:
        argv: Optional list of CLI tokens (defaults to ``sys.argv[1:]``).

    Raises:
        SystemExit: When arguments are missing, non-numeric, or unsupported.
    """
    # Use passed arguments (useful in tests) or fall back to sys.argv[1:].
    args = sys.argv[1:] if argv is None else argv

    if len(args) != 2:
        print("Usage: python -m logistics.units <value> <km|kg>")
        raise SystemExit(1)

    # Parse the numeric value and normalize the unit string.
    try:
        value = float(args[0])
    except ValueError:
        print(f"Invalid number: {args[0]}")
        raise SystemExit(1) from None

    unit = args[1].strip().lower()

    # Dispatch to the matching conversion function and format to 2 decimals.
    if unit == "km":
        print(f"{km_to_miles(value):.2f} miles")
    elif unit == "kg":
        print(f"{kg_to_lb(value):.2f} lb")
    else:
        print(f"Unsupported unit: {args[1]}. Use 'km' or 'kg'.")
        raise SystemExit(1)


# Only execute CLI logic when run directly; importing this module prints nothing.
if __name__ == "__main__":
    main()
