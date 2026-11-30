"""Electricity Bill Package.

Exposes public data structures and helper functions for calculating
residential electricity bills across tiered tariff slabs.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

from electricity_bill.billing import (
    ElectricityStatement,
    compute_energy_charge,
    format_bill_summary,
    generate_electricity_bill,
)

__all__ = [
    "ElectricityStatement",
    "compute_energy_charge",
    "format_bill_summary",
    "generate_electricity_bill",
]
