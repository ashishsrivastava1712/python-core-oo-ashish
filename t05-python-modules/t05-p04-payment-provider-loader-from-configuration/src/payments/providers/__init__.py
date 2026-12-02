"""Problem 5.4: Payment Provider Loader — Providers Subpackage (Hard).

Problem:
    Mark ``payments.providers`` as a subpackage holding dynamically loaded
    payment provider modules (``razorpay`` and ``stripe``).

Approach:
    1. Keep the subpackage ``__init__.py`` lightweight so provider modules
       are imported on demand by ``payments.loader.get_provider``.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

AVAILABLE_PROVIDERS: tuple[str, ...] = ("razorpay", "stripe")

__all__ = ["AVAILABLE_PROVIDERS"]
