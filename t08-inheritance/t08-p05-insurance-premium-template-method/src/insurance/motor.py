"""Problem 8.5: Insurance Premium Engine — Motor Policy (Hard).

Problem:
    Implement ``MotorPolicy`` using the ``Policy`` template method where base
    premium is 3% of the vehicle's Insured Declared Value (``idv``) and a
    No-Claim Bonus (``ncb_pct``) reduces the base premium by ``ncb_pct%``.

Approach:
    1. Subclass ``Policy`` with ``idv`` and ``ncb_pct=0``.
    2. Override ``base_premium()`` returning ``0.03 * idv``.
    3. Override ``discounts()`` returning ``base_premium() * (ncb_pct / 100)``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .policy import Policy


class MotorPolicy(Policy):
    """Motor insurance policy priced by IDV and No-Claim Bonus percentage."""

    BASE_RATE: float = 0.03

    def __init__(self, idv: int | float, ncb_pct: int | float = 0) -> None:
        """Initialize a motor insurance policy.

        Args:
            idv: Insured Declared Value of the vehicle (must be positive).
            ncb_pct: No-Claim Bonus percentage between 0 and 100 (default ``0``).

        Raises:
            ValueError: If ``idv <= 0`` or ``ncb_pct`` is outside 0..100.
        """
        if idv <= 0:
            raise ValueError("idv must be positive")
        if not (0 <= ncb_pct <= 100):
            raise ValueError("ncb_pct must be between 0 and 100")

        self.idv: int | float = idv
        self.ncb_pct: int | float = ncb_pct

    def base_premium(self) -> float:
        """Return 3% of the vehicle IDV as the base motor premium."""
        return float(self.idv * self.BASE_RATE)

    def discounts(self) -> float:
        """Return the No-Claim Bonus discount as ``ncb_pct%`` of base premium."""
        return self.base_premium() * (self.ncb_pct / 100)
