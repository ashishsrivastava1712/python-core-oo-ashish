"""Electricity Bill by Tariff Slabs package.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from .billing import FIXED_CHARGE, calculate_bill, format_bill

__all__ = ["FIXED_CHARGE", "calculate_bill", "format_bill"]
