"""Problem 9.5: Multi-Country Tax Calculators — Base Types & Contract (Hard).

Problem:
    A global SaaS billing platform must compute regional taxes accurately
    using exact `Decimal` arithmetic across multiple jurisdictions (India,
    UAE, California) without float rounding bugs.

Approach:
    1. Define a simple, immutable `Money` value object backed by `Decimal`
       so monetary calculations stay exact and format as `Money(180.00, 'INR')`.
    2. Define `UnknownRegionError(ValueError)` for unsupported region codes.
    3. Define `TaxPolicy(ABC)` with an abstract `compute(amount: Money) -> Money`
       method and a small shared helper for percentage-based tax rounding.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from decimal import Decimal, ROUND_HALF_UP


class UnknownRegionError(ValueError):
    """Raised when a tax calculation is requested for an unregistered region."""


class Money:
    """Simple immutable monetary value object using exact Decimal arithmetic."""

    def __init__(self, amount: Decimal | int | float | str, currency: str) -> None:
        """Create a Money object with a Decimal amount and currency code.

        Args:
            amount: Monetary value (converted safely to `Decimal`).
            currency: Three-letter ISO currency code such as `'INR'`, `'AED'`, `'USD'`.

        Raises:
            ValueError: If `currency` is blank.
        """
        cleaned_currency = currency.strip().upper()
        if not cleaned_currency:
            raise ValueError("Currency code cannot be empty.")

        # Convert via str() when needed so floats like 72.5 stay exact in Decimal.
        self._amount = (
            amount if isinstance(amount, Decimal) else Decimal(str(amount))
        )
        self._currency = cleaned_currency

    @property
    def amount(self) -> Decimal:
        """Return the exact Decimal amount."""
        return self._amount

    @property
    def currency(self) -> str:
        """Return the uppercase currency code."""
        return self._currency

    def __eq__(self, other: object) -> bool:
        """Compare two Money instances by exact amount and currency."""
        if not isinstance(other, Money):
            return NotImplemented
        return self._amount == other._amount and self._currency == other._currency

    def __repr__(self) -> str:
        """Return workbook-style display like `Money(180.00, 'INR')`."""
        return f"Money({self._amount:.2f}, {self._currency!r})"


class TaxPolicy(ABC):
    """Abstract base class for region-specific tax calculation policies."""

    @abstractmethod
    def compute(self, amount: Money) -> Money:
        """Calculate the tax owed on `amount` for this region.

        Args:
            amount: Taxable subtotal as a `Money` value.

        Returns:
            Tax amount as a `Money` value in the same currency.
        """

    @staticmethod
    def apply_rate(amount: Money, rate: Decimal) -> Money:
        """Multiply `amount` by `rate` and round half-up to 2 decimal places.

        Args:
            amount: Non-negative monetary amount to tax.
            rate: Tax rate as a Decimal fraction (e.g., `Decimal('0.18')`).

        Returns:
            Rounded tax `Money` value in the same currency.

        Raises:
            ValueError: If `amount.amount` is negative.
        """
        if amount.amount < Decimal("0"):
            raise ValueError("Taxable amount cannot be negative.")

        # Quantize to 2 decimal places using standard commercial rounding.
        tax_value = (amount.amount * rate).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )
        return Money(tax_value, amount.currency)
