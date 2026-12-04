"""Problem 8.5: Insurance Premium Engine with Template Method — Base Policy (Hard).

Problem:
    Define an insurance premium calculation skeleton where every policy type
    follows the exact same formula — ``base_premium() + risk_loading() -
    discounts()`` — while delegating individual pricing steps to concrete
    policy subclasses.

Approach:
    1. Define abstract base class ``Policy(ABC)``.
    2. Implement concrete template method ``premium()`` that calls
       ``base_premium() + risk_loading() - discounts()`` and rounds to 2
       decimal places.
    3. Declare ``base_premium()`` as ``@abstractmethod`` so every policy must
       define its base calculation, and provide default hook methods
       ``risk_loading() -> 0.0`` and ``discounts() -> 0.0`` that subclasses
       override as needed.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class Policy(ABC):
    """Abstract insurance policy implementing the Template Method pattern."""

    def premium(self) -> float:
        """Compute final policy premium using the fixed template workflow.

        Returns:
            Final payable premium: ``base_premium() + risk_loading() - discounts()``.
        """
        # Fixed algorithm skeleton shared by every insurance product.
        total = self.base_premium() + self.risk_loading() - self.discounts()
        return round(float(total), 2)

    @abstractmethod
    def base_premium(self) -> float:
        """Return the base premium before risk loadings or discounts."""

    def risk_loading(self) -> float:
        """Return any extra risk surcharge (defaults to ``0.0``)."""
        return 0.0

    def discounts(self) -> float:
        """Return any applicable policy discount (defaults to ``0.0``)."""
        return 0.0
