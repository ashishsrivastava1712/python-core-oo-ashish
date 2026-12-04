"""Problem 9.4: Airline Dynamic Pricing Strategies — Main Demo (Medium).

Problem:
    Demonstrate composing `LastMinute`, `EarlyBird`, and `Loyalty` pricing
    strategies on a sample booking.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Run `price(base=5000, context={'days_to_departure': 3, 'tier': 'Gold'},
       strategies=[LastMinute(), EarlyBird(), Loyalty()])`.
    3. Print the resulting final fare (`6650.0`).

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from pricing import EarlyBird, LastMinute, Loyalty, price


def main() -> None:
    """Run the sample airline dynamic pricing demonstration."""
    # Sample booking: 3 days before departure (+40%) and Gold tier (-5%).
    context = {"days_to_departure": 3, "tier": "Gold"}
    strategies = [LastMinute(), EarlyBird(), Loyalty()]

    final_fare = price(5000, context, strategies)
    print(final_fare)


if __name__ == "__main__":
    main()
