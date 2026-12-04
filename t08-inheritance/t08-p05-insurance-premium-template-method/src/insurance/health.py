"""Problem 8.5: Insurance Premium Engine — Health Policy (Hard).

Problem:
    Implement ``HealthPolicy`` using the ``Policy`` template method where
    base premium is 1% of ``sum_insured``, applicants aged 40 or older incur
    a 20% risk loading on the base premium, and smokers incur an additional
    30% risk loading on the base premium.

Approach:
    1. Subclass ``Policy`` with ``age``, ``sum_insured``, and ``smoker=False``.
    2. Override ``base_premium()`` returning ``0.01 * sum_insured``.
    3. Override ``risk_loading()`` adding ``0.20 * base`` if ``age >= 40``
       and ``0.30 * base`` if ``smoker`` is True.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from .policy import Policy


class HealthPolicy(Policy):
    """Health insurance policy priced by sum insured, age, and smoker status."""

    BASE_RATE: float = 0.01
    AGE_RISK_THRESHOLD: int = 40
    AGE_LOADING_RATE: float = 0.20
    SMOKER_LOADING_RATE: float = 0.30

    def __init__(
        self,
        age: int,
        sum_insured: int | float,
        smoker: bool = False,
    ) -> None:
        """Initialize a health insurance policy.

        Args:
            age: Applicant's age in years (must be positive).
            sum_insured: Coverage amount (must be positive).
            smoker: Whether the applicant is a smoker (default ``False``).

        Raises:
            ValueError: If ``age`` or ``sum_insured`` is not positive.
        """
        if age <= 0:
            raise ValueError("age must be positive")
        if sum_insured <= 0:
            raise ValueError("sum_insured must be positive")

        self.age: int = age
        self.sum_insured: int | float = sum_insured
        self.smoker: bool = smoker

    def base_premium(self) -> float:
        """Return 1% of ``sum_insured`` as the base health premium."""
        return float(self.sum_insured * self.BASE_RATE)

    def risk_loading(self) -> float:
        """Return combined age (>= 40 -> +20%) and smoker (+30%) loadings."""
        base = self.base_premium()
        loading = 0.0

        # Apply 20% loading for applicants aged 40 or older.
        if self.age >= self.AGE_RISK_THRESHOLD:
            loading += base * self.AGE_LOADING_RATE

        # Apply 30% loading for smokers.
        if self.smoker:
            loading += base * self.SMOKER_LOADING_RATE

        return loading
