"""Problem 9.4: Airline Dynamic Pricing Strategies — Strategy Base (Medium).

Problem:
    An airline calculates final ticket fares by piping a base fare through
    a chain of independent pricing rules (last-minute surge, early-bird
    discount, loyalty discount). Each rule must follow a uniform interface.

Approach:
    Define `PricingStrategy(ABC)` with one abstract method `apply(current_price,
    context) -> float` so new pricing rules can be added without modifying the
    fare calculator (Open/Closed Principle).

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class PricingStrategy(ABC):
    """Abstract base class for composable airline fare pricing rules."""

    @abstractmethod
    def apply(self, current_price: float, context: dict[str, Any]) -> float:
        """Adjust `current_price` based on booking `context`.

        Args:
            current_price: Ticket price before this rule runs.
            context: Dictionary containing booking metadata such as
                `days_to_departure` and `tier`.

        Returns:
            Updated ticket price after applying this pricing rule.
        """
