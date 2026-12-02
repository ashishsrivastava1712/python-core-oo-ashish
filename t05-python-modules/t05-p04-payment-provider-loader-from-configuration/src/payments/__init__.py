"""Problem 5.4: Payment Provider Loader Package Root (Hard).

Problem:
    Expose ``get_provider`` and ``ProviderNotFoundError`` directly from the
    top-level ``payments`` package.

Approach:
    1. Re-export ``get_provider`` and ``ProviderNotFoundError`` from
       ``.loader``.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from .loader import ProviderNotFoundError, get_provider

__all__ = ["ProviderNotFoundError", "get_provider"]
