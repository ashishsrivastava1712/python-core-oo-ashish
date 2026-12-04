"""Problem 9.4: Airline Dynamic Pricing Strategies — Concrete Rules (Medium).

Problem:
    Implement three concrete pricing rules for airline fares:
    - `LastMinute`: +40% surcharge when `days_to_departure <= 7`.
    - `EarlyBird`: -15% discount when `days_to_departure > 60`.
    - `Loyalty`: -5% discount when customer `tier == 'Gold'`.

Approach:
    Subclass `PricingStrategy` for each rule and override `apply()`. If a
    rule's condition does not match the booking context, return `current_price`
    unchanged so rules compose cleanly in any sequence.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from typing import Any

from pricing.base import PricingStrategy


class LastMinute(PricingStrategy):
    """Adds a 40% surcharge for bookings made within 7 days of departure."""

    SURCHARGE_MULTIPLIER: float = 1.40

    def apply(self, current_price: float, context: dict[str, Any]) -> float:
        """Apply +40% if `days_to_departure <= 7`, else leave price unchanged.

        Args:
            current_price: Current running fare.
            context: Booking metadata dictionary.

        Returns:
            Adjusted fare.
        """
        days = context.get("days_to_departure")
        if days is not None and days <= 7:
            return current_price * self.SURCHARGE_MULTIPLIER
        return current_price


class EarlyBird(PricingStrategy):
    """Gives a 15% discount for bookings made more than 60 days ahead."""

    DISCOUNT_MULTIPLIER: float = 0.85

    def apply(self, current_price: float, context: dict[str, Any]) -> float:
        """Apply -15% if `days_to_departure > 60`, else leave price unchanged.

        Args:
            current_price: Current running fare.
            context: Booking metadata dictionary.

        Returns:
            Adjusted fare.
        """
        days = context.get("days_to_departure")
        if days is not None and days > 60:
            return current_price * self.DISCOUNT_MULTIPLIER
        return current_price


class Loyalty(PricingStrategy):
    """Gives a 5% discount to Gold-tier loyalty members."""

    GOLD_MULTIPLIER: float = 0.95

    def apply(self, current_price: float, context: dict[str, Any]) -> float:
        """Apply -5% if `tier == 'Gold'`, else leave price unchanged.

        Args:
            current_price: Current running fare.
            context: Booking metadata dictionary.

        Returns:
            Adjusted fare.
        """
        if context.get("tier") == "Gold":
            return current_price * self.GOLD_MULTIPLIER
        return current_price
