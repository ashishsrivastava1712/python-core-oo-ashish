"""Multi-Country Tax Calculators package exports.

Problem:
    Expose `Money`, `TaxPolicy`, `UnknownRegionError`, `register`, and
    `tax_for` cleanly from the `tax` package.

Approach:
    Re-export the core types, decorator, and dispatch function.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from tax.base import Money, TaxPolicy, UnknownRegionError
from tax.calculator import tax_for
from tax.registry import register

__all__ = ["Money", "TaxPolicy", "UnknownRegionError", "register", "tax_for"]
