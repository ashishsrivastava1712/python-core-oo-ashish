"""Problem 5.5: Fixing a Circular Import in a Banking Package — Broken Package (Hard).

Problem:
    Reproduce a classic Python circular import bug where ``bank.accounts``
    and ``bank.transactions`` import each other at module import time.

Approach:
    1. Keep ``__init__.py`` minimal so importing ``bank.accounts`` directly
       triggers the mutual import cycle and raises ``ImportError``.

Author: Ashish Srivastava
Date: 03/12/2026
"""
