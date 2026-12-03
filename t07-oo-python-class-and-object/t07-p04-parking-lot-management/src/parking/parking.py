"""Problem 7.4: Parking Lot Management (Medium).

Problem:
    Model a parking lot with fixed capacity and an hourly parking fee
    (``HOURLY_RATE = 30``) that issues sequential ticket IDs starting from 1,
    prevents over-capacity parking, validates ticket IDs on exit, and
    exposes ``available_slots`` as a read-only property.

Approach:
    1. Define custom domain exceptions ``LotFullError`` and
       ``InvalidTicketError``.
    2. Store active tickets in a private dictionary ``_active_tickets``
       mapping ``ticket_id -> plate`` and track ``_next_ticket_id`` starting
       at ``1``.
    3. In ``park(plate)``, raise ``LotFullError("No free slots")`` when full;
       otherwise issue the next ticket ID and record the vehicle.
    4. In ``leave(ticket_id, hours)``, validate the ticket and hours, free
       the slot, and return ``hours * self.HOURLY_RATE``.
    5. Expose ``available_slots`` as a read-only ``@property``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations


class LotFullError(Exception):
    """Raised when a vehicle tries to park in a full parking lot."""


class InvalidTicketError(Exception):
    """Raised when an unknown or already-closed ticket ID is presented."""


class ParkingLot:
    """Manages parking slots, ticket issuance, and hourly fee calculation."""

    # Standard hourly parking fee shared across all ParkingLot instances.
    HOURLY_RATE: int = 30

    def __init__(self, capacity: int) -> None:
        """Initialize a parking lot with a fixed positive ``capacity``.

        Args:
            capacity: Total number of parking slots available.

        Raises:
            ValueError: If ``capacity`` is not positive.
        """
        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        self.capacity: int = capacity
        # Map active ticket_id -> vehicle license plate.
        self._active_tickets: dict[int, str] = {}
        # Sequential ticket counter starting at 1.
        self._next_ticket_id: int = 1

    @property
    def available_slots(self) -> int:
        """Return the number of currently free parking slots (read-only)."""
        return self.capacity - len(self._active_tickets)

    def park(self, plate: str) -> int:
        """Park a vehicle and return its newly issued ticket ID.

        Args:
            plate: Vehicle registration plate number.

        Returns:
            Sequential integer ticket ID starting from 1.

        Raises:
            LotFullError: If no parking slots are currently available.
        """
        # Reject entry if every slot is currently occupied.
        if self.available_slots == 0:
            raise LotFullError("No free slots")

        # Assign the next sequential ticket ID and occupy one slot.
        ticket_id = self._next_ticket_id
        self._next_ticket_id += 1
        self._active_tickets[ticket_id] = plate
        return ticket_id

    def leave(self, ticket_id: int, hours: int) -> int:
        """Release a parking slot for ``ticket_id`` and return the fee.

        Args:
            ticket_id: Active ticket ID returned by ``park()``.
            hours: Duration parked in whole hours (must be positive).

        Returns:
            Total parking fee (``hours * HOURLY_RATE``).

        Raises:
            InvalidTicketError: If ``ticket_id`` is not currently active.
            ValueError: If ``hours`` is not positive.
        """
        if ticket_id not in self._active_tickets:
            raise InvalidTicketError(f"Invalid ticket: {ticket_id}")
        if hours <= 0:
            raise ValueError("Parked hours must be positive")

        # Free the slot by removing the ticket and compute the parking fee.
        del self._active_tickets[ticket_id]
        return hours * self.HOURLY_RATE
