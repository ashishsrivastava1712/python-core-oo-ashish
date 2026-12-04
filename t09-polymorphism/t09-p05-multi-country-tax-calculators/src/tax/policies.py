"""Problem 9.5: Multi-Country Tax Calculators — Regional Policies (Hard).

Problem:
    Implement tax policies for India (18% GST), UAE (5% VAT), and California
    (7.25% sales tax) and register each one declaratively with `@register`.

Approach:
    Decorate each concrete `TaxPolicy` subclass with `@register(region_code)`
    and delegate rate calculation to `self.apply_rate(amount, rate)`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from decimal import Decimal

from tax.base import Money, TaxPolicy
from tax.registry import register


@register("IN")
class IndiaTax(TaxPolicy):
    """India Goods and Services Tax (18% GST)."""

    RATE = Decimal("0.18")

    def compute(self, amount: Money) -> Money:
        """Compute 18% GST on `amount`."""
        return self.apply_rate(amount, self.RATE)


@register("AE")
class UaeTax(TaxPolicy):
    """United Arab Emirates Value Added Tax (5% VAT)."""

    RATE = Decimal("0.05")

    def compute(self, amount: Money) -> Money:
        """Compute 5% VAT on `amount`."""
        return self.apply_rate(amount, self.RATE)


@register("US-CA")
class CaliforniaTax(TaxPolicy):
    """California state sales tax (7.25%)."""

    RATE = Decimal("0.0725")

    def compute(self, amount: Money) -> Money:
        """Compute 7.25% California sales tax on `amount`."""
        return self.apply_rate(amount, self.RATE)
