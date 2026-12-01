"""Hospital OPD Queue Manager.

Simulates an outpatient department waiting line built on Python lists.
Supports regular patient registrations at the back of the queue, emergency
insertions at the front, cancellations for waiting patients, and serving
patients in priority order while recording discharged and remaining patients.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypedDict


class QueueSummary(TypedDict):
    """Structured snapshot of served and remaining OPD patients."""

    served: list[str]
    waiting: list[str]


def _extract_patient_name(event: Sequence[str], action: str) -> str:
    """Validate and return the patient name associated with a queue action."""
    # Ensure a second tuple element exists and is not blank whitespace.
    if len(event) < 2 or not event[1].strip():
        raise ValueError(f"Action '{action}' requires a non-empty patient name.")
    return event[1].strip()


def run_opd_queue(events: Sequence[tuple[str, ...]]) -> QueueSummary:
    """Execute a sequence of OPD desk events and return served and waiting lists.

    Supported operations:
        - ("register", name): append patient to the tail of the waiting list.
        - ("emergency", name): place patient at index 0 for immediate attention.
        - ("cancel", name): remove the first matching waiting patient if present.
        - ("next",): pop index 0 and record the patient as served.

    Args:
        events: Ordered sequence of operation tuples describing desk activity.

    Returns:
        A QueueSummary mapping with 'served' and 'waiting' patient lists.

    Raises:
        ValueError: If an event is empty, missing a patient name, or uses an
            unrecognized operation keyword.
    """
    waiting_line: list[str] = []
    served_patients: list[str] = []

    # Replay each desk event sequentially to update the live queue state.
    for event in events:
        if not event:
            raise ValueError("Queue event tuple cannot be empty.")

        action = event[0].strip().lower()

        if action == "register":
            # Standard arrivals join the rear of the waiting line in O(1) amortized time.
            patient_name = _extract_patient_name(event, action)
            waiting_line.append(patient_name)
        elif action == "emergency":
            # Emergency cases bypass the queue and are placed at index 0.
            patient_name = _extract_patient_name(event, action)
            waiting_line.insert(0, patient_name)
        elif action == "cancel":
            # Remove the patient only if they have not already been served or absent.
            patient_name = _extract_patient_name(event, action)
            if patient_name in waiting_line:
                waiting_line.remove(patient_name)
        elif action == "next":
            # Serve the front patient; list.pop(0) shifts remaining entries in O(n).
            if waiting_line:
                next_patient = waiting_line.pop(0)
                served_patients.append(next_patient)
        else:
            raise ValueError(f"Unsupported OPD queue action: '{action}'.")

    return {"served": served_patients, "waiting": waiting_line}


def _run_demo() -> None:
    """Demonstrate the OPD queue manager with sample clinic operations."""
    sample_events: list[tuple[str, ...]] = [
        ("register", "Ananya"),
        ("register", "Vikram"),
        ("register", "Neha"),
        ("emergency", "Rohan"),
        ("next",),
        ("cancel", "Vikram"),
        ("next",),
        ("register", "Kavita"),
        ("next",),
    ]

    summary = run_opd_queue(sample_events)
    print(f"Served patients : {summary['served']}")
    print(f"Waiting patients: {summary['waiting']}")


if __name__ == "__main__":
    _run_demo()
