"""Problem 8.5: Insurance Premium Engine — Package Root (Hard).

Problem:
    Re-export ``Policy``, ``HealthPolicy``, and ``MotorPolicy`` from the
    ``insurance`` package.

Approach:
    1. Import the abstract base class and concrete policies from their
       respective modules.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .health import HealthPolicy
from .motor import MotorPolicy
from .policy import Policy

__all__ = ["HealthPolicy", "MotorPolicy", "Policy"]
