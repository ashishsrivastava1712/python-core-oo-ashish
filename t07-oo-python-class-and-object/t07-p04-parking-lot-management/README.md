# P04 - Parking Lot Management

## Problem Overview

Build an object-oriented `ParkingLot` manager that enforces slot capacity, issues sequential ticket numbers, tracks active vehicle registrations, calculates hourly parking charges (`RATE_PER_HOUR = 30`), and raises custom exceptions for domain errors.

## Package Layout

```text
t07-p04-parking-lot-management/
├── main.py
├── pyproject.toml
├── requirements.txt
├── README.md
└── src/
    └── parking/
        ├── __init__.py
        └── parking.py
```

## Design and Behavior

- `ParkingLot(capacity)` requires a positive integer capacity and initializes internal ticket tracking (`_tickets`, `_next_ticket_id`).
- `park(plate)` normalizes the registration number, raises `LotFullError` if no slots remain, and returns a unique sequential ticket ID.
- `leave(ticket_id, hours)` validates positive duration and active ticket membership (raising `InvalidTicketError` otherwise), frees the slot, and returns `hours * RATE_PER_HOUR`.
- `available_slots` and `occupied_slots` provide read-only visibility into current lot utilization.

## Usage

Run the simulation script:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Run the module demo directly:

```powershell
$env:PYTHONPATH = "src"
python -m parking.parking
```

## Sample Output

```text
Parked KA05MN4821 -> Ticket #1
Parked MH12PQ7390 -> Ticket #2
Could not park DL03RS1154: No free slots available in the parking lot.
Ticket #1 exited after 3 hours -> Fee: Rs. 90
Available slots remaining: 1
Re-exit check caught expected error: Ticket 1 is not active or does not exist.
```
