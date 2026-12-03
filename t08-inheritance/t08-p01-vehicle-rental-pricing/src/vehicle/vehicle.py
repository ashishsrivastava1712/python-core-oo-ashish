"""Problem 8.1: Vehicle Rental Pricing (Easy).

Problem:
    Model a vehicle rental pricing hierarchy where every vehicle charges
    ``daily_rate * days``, bikes use the base rate directly (500/day), and
    cars charge 2000/day plus a mandatory insurance fee of 300/day.

Approach:
    1. Define base class ``Vehicle(name, daily_rate)`` with
       ``rent_cost(days)`` computing ``daily_rate * days``.
    2. Define ``Car(name)`` inheriting from ``Vehicle`` with
       ``daily_rate=2000`` and overriding ``rent_cost(days)`` using
       ``super().rent_cost(days) + 300 * days``.
    3. Define ``Bike(name)`` inheriting from ``Vehicle`` with
       ``daily_rate=500``, reusing ``Vehicle.rent_cost`` directly.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations


class Vehicle:
    """Base rental vehicle with a per-day rental rate."""

    def __init__(self, name: str, daily_rate: int | float) -> None:
        """Initialize a rental vehicle.

        Args:
            name: Vehicle model or display name.
            daily_rate: Base rental price per day (must be positive).

        Raises:
            ValueError: If ``daily_rate`` is not positive.
        """
        if daily_rate <= 0:
            raise ValueError("daily_rate must be positive")

        self.name: str = name
        self.daily_rate: int | float = daily_rate

    def rent_cost(self, days: int) -> int | float:
        """Calculate the base rental cost for ``days`` days.

        Args:
            days: Number of rental days (must be positive).

        Returns:
            Total base rental cost.

        Raises:
            ValueError: If ``days`` is not positive.
        """
        if days <= 0:
            raise ValueError("days must be positive")

        return self.daily_rate * days


class Car(Vehicle):
    """Rental car charging 2000/day plus 300/day insurance."""

    DAILY_RATE: int = 2000
    INSURANCE_PER_DAY: int = 300

    def __init__(self, name: str) -> None:
        """Initialize a rental car with the standard car daily rate.

        Args:
            name: Car model name.
        """
        super().__init__(name=name, daily_rate=self.DAILY_RATE)

    def rent_cost(self, days: int) -> int | float:
        """Calculate total car rental cost including daily insurance.

        Args:
            days: Number of rental days (must be positive).

        Returns:
            Base rental cost plus ``300 * days`` insurance fee.
        """
        # Reuse base calculation via super() and add mandatory car insurance.
        return super().rent_cost(days) + self.INSURANCE_PER_DAY * days


class Bike(Vehicle):
    """Rental bike charging 500/day with no extra insurance surcharge."""

    DAILY_RATE: int = 500

    def __init__(self, name: str) -> None:
        """Initialize a rental bike with the standard bike daily rate.

        Args:
            name: Bike model name.
        """
        super().__init__(name=name, daily_rate=self.DAILY_RATE)
