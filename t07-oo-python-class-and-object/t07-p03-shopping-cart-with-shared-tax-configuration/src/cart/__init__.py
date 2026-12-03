"""Problem 7.3: Shopping Cart with Shared Tax Configuration — Package Root (Medium).

Problem:
    Re-export ``Cart`` cleanly from the ``cart`` package.

Approach:
    1. Import ``Cart`` from ``.cart`` and declare ``__all__``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .cart import Cart

__all__ = ["Cart"]
