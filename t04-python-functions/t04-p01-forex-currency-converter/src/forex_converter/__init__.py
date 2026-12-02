"""Forex Currency Converter package.

Exposes the default USD-anchored currency rate table and the `convert` function
for converting monetary amounts between supported currencies with an optional
keyword-only service fee percentage.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from forex_converter.converter import DEFAULT_USD_RATES, convert

__all__ = ["DEFAULT_USD_RATES", "convert"]
