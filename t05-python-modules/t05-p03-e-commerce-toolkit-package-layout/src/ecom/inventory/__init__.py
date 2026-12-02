"""Problem 5.3: E-Commerce Toolkit Package Layout — Inventory Subpackage (Medium).

Problem:
    Expose stock checking and reservation helpers cleanly from
    ``ecom.inventory``.

Approach:
    1. Re-export ``is_in_stock`` and ``reserve_stock`` from ``.stock`` via
       relative imports.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from .stock import is_in_stock, reserve_stock

__all__ = ["is_in_stock", "reserve_stock"]
