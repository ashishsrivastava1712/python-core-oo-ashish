"""Problem 11.5: Order Fulfillment Saga Runner — Main Demo (Hard).

Problem:
    Demonstrate an order-fulfillment saga where `reserve_stock` and
    `charge_card` succeed, `create_shipment` fails, and the runner rolls back
    completed steps in reverse order (`refund`, then `release_stock`).

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Define simple forward and compensation step functions.
    3. Execute `run_saga(steps)` and print the exact trace list.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations

import logging
from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from saga import SagaStep, run_saga


def reserve_stock() -> None:
    """Reserve inventory items for the order."""


def release_stock() -> None:
    """Compensate by releasing previously reserved inventory."""


def charge_card() -> None:
    """Charge the customer's payment card."""


def refund() -> None:
    """Compensate by refunding the customer's payment card."""


def create_shipment() -> None:
    """Simulate a carrier outage during shipment creation."""
    raise RuntimeError("carrier API unreachable")


def cancel_shipment() -> None:
    """Compensate by canceling a created shipment."""


def main() -> None:
    """Run the sample order-fulfillment saga and print the execution trace."""
    # Keep stdout clean for the sample trace while allowing logger hooks.
    logging.getLogger("saga").addHandler(logging.NullHandler())

    steps = [
        SagaStep(action=reserve_stock, compensate=release_stock),
        SagaStep(action=charge_card, compensate=refund),
        SagaStep(action=create_shipment, compensate=cancel_shipment),
    ]

    trace = run_saga(steps)
    print(trace)


if __name__ == "__main__":
    main()
