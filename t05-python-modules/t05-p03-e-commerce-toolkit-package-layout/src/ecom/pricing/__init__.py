"""Problem 5.3: E-Commerce Toolkit Package Layout — Pricing Subpackage (Medium).

Problem:
    Expose tax and discount helpers cleanly from ``ecom.pricing``.

Approach:
    1. Re-export ``gst`` from ``.tax`` and ``apply_discount`` from
       ``.discount`` using relative imports.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from .discount import apply_discount
from .tax import gst

__all__ = ["apply_discount", "gst"]
