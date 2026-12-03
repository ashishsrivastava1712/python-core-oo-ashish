"""Problem 7.5: Money Value Object (Hard).

Problem:
    Build an immutable ``Money`` value object backed by ``decimal.Decimal``
    that supports safe same-currency addition, subtraction, integer
    multiplication, ordering, equality, hashing (usable in sets and dict keys),
    and raises ``CurrencyMismatchError`` whenever different currencies are
    mixed in arithmetic or comparisons.

Approach:
    1. Define ``CurrencyMismatchError(Exception)`` for cross-currency errors.
    2. Store quantized ``Decimal`` amount (2 decimal places) and uppercase
       currency code in private attributes, blocking attribute mutation via
       ``__setattr__`` and ``__delattr__``.
    3. Implement dunder methods ``__add__``, ``__sub__``, ``__mul__`` (and
       ``__rmul__``), ``__eq__``, ``__lt__``, ``__hash__``, and ``__repr__``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal

TWO_PLACES = Decimal("0.01")


class CurrencyMismatchError(Exception):
    """Raised when performing arithmetic or ordering across different currencies."""


class Money:
    """Immutable value object representing a monetary amount and currency."""

    def __init__(self, amount: Decimal | int | str, currency: str) -> None:
        """Create an immutable ``Money`` instance.

        Args:
            amount: Monetary amount as ``Decimal``, ``int``, or numeric ``str``.
            currency: 3-letter ISO currency code (e.g., ``'INR'``, ``'USD'``).

        Raises:
            TypeError: If ``amount`` is a ``float`` (use ``Decimal`` or ``str``).
            ValueError: If ``currency`` is blank.
        """
        # Reject floats to prevent binary floating-point rounding bugs.
        if isinstance(amount, float) or isinstance(amount, bool):
            raise TypeError("Use Decimal, int, or str for exact monetary amounts")

        clean_currency = currency.strip().upper()
        if not clean_currency:
            raise ValueError("Currency code cannot be empty")

        # Quantize to 2 decimal places so representations and hashes stay consistent.
        quantized = Decimal(amount).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)

        # Use object.__setattr__ because __setattr__ is locked for immutability.
        object.__setattr__(self, "_amount", quantized)
        object.__setattr__(self, "_currency", clean_currency)

    @property
    def amount(self) -> Decimal:
        """Return the exact ``Decimal`` amount."""
        return self._amount

    @property
    def currency(self) -> str:
        """Return the uppercase currency code."""
        return self._currency

    def __setattr__(self, name: str, value: object) -> None:
        """Prevent attribute reassignment to keep ``Money`` immutable."""
        raise AttributeError("Money objects are immutable")

    def __delattr__(self, name: str) -> None:
        """Prevent attribute deletion to keep ``Money`` immutable."""
        raise AttributeError("Money objects are immutable")

    def __add__(self, other: object) -> Money:
        """Add two ``Money`` objects of the same currency.

        Args:
            other: Another ``Money`` instance.

        Returns:
            A new ``Money`` instance holding the sum.

        Raises:
            CurrencyMismatchError: If the currencies do not match.
        """
        if not isinstance(other, Money):
            return NotImplemented
        if self._currency != other._currency:
            raise CurrencyMismatchError(
                f"cannot add {self._currency} to {other._currency}"
            )
        return Money(self._amount + other._amount, self._currency)

    def __sub__(self, other: object) -> Money:
        """Subtract another ``Money`` object of the same currency.

        Args:
            other: Another ``Money`` instance.

        Returns:
            A new ``Money`` instance holding the difference.

        Raises:
            CurrencyMismatchError: If the currencies do not match.
        """
        if not isinstance(other, Money):
            return NotImplemented
        if self._currency != other._currency:
            raise CurrencyMismatchError(
                f"cannot subtract {other._currency} from {self._currency}"
            )
        return Money(self._amount - other._amount, self._currency)

    def __mul__(self, factor: object) -> Money:
        """Multiply this ``Money`` value by an integer quantity.

        Args:
            factor: Integer multiplier (booleans are rejected).

        Returns:
            A new ``Money`` instance scaled by ``factor``.
        """
        # Reject bool explicitly because bool is a subclass of int in Python.
        if not isinstance(factor, int) or isinstance(factor, bool):
            return NotImplemented
        return Money(self._amount * factor, self._currency)

    def __rmul__(self, factor: object) -> Money:
        """Support ``int * Money`` in addition to ``Money * int``."""
        return self.__mul__(factor)

    def __eq__(self, other: object) -> bool:
        """Return True when both amount and currency match."""
        if not isinstance(other, Money):
            return NotImplemented
        return self._amount == other._amount and self._currency == other._currency

    def __lt__(self, other: object) -> bool:
        """Compare two same-currency ``Money`` objects for sorting.

        Raises:
            CurrencyMismatchError: If the currencies do not match.
        """
        if not isinstance(other, Money):
            return NotImplemented
        if self._currency != other._currency:
            raise CurrencyMismatchError(
                f"cannot compare {self._currency} with {other._currency}"
            )
        return self._amount < other._amount

    def __hash__(self) -> int:
        """Return a hash based on ``(amount, currency)`` for sets and dicts."""
        return hash((self._amount, self._currency))

    def __repr__(self) -> str:
        """Return a clean representation such as ``Money(150.50, 'INR')``."""
        return f"Money({self._amount:.2f}, {self._currency!r})"
