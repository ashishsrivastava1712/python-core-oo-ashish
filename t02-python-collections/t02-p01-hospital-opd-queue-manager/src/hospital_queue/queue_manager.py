"""Hospital OPD Queue Manager (Topic 2.1 - Easy).

Problem:
    Manage a hospital outpatient (OPD) waiting list using a Python ``list``
    that processes four operations represented as tuples:
      - ``('register', name)``  : add a regular patient to the back of the queue
      - ``('emergency', name)`` : insert an urgent patient at the front
      - ``('cancel', name)``    : remove a patient who leaves before their turn
      - ``('next',)``           : call the front patient for consultation

Approach:
    1. Keep two plain Python lists: ``waiting`` and ``served``.
    2. Loop through each action tuple and apply ``append``, ``insert(0, ...)``,
       ``remove``, or ``pop(0)`` accordingly.
    3. Return ``(served, waiting)`` after all events are processed.
    4. Note: ``list.pop(0)`` and ``list.insert(0, ...)`` are ``O(n)`` because
       every remaining element shifts by one index; for very large queues,
       ``collections.deque`` provides ``O(1)`` ``popleft()`` and ``appendleft()``.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

Action = tuple[str] | tuple[str, str]


def process_opd_queue(actions: list[Action]) -> tuple[list[str], list[str]]:
    """Process OPD queue actions and return ``(served, waiting)`` lists.

    Args:
        actions: Ordered list of action tuples (``register``, ``emergency``,
            ``cancel``, or ``next``).

    Returns:
        A tuple ``(served, waiting)`` containing the names of served patients
        in consultation order and the patients still waiting.

    Raises:
        ValueError: If an unrecognized action name is encountered.
    """
    waiting: list[str] = []
    served: list[str] = []

    for action in actions:
        op = action[0]

        if op == "register":
            # Regular arrival joins the back of the waiting list (O(1) amortized).
            waiting.append(action[1])
        elif op == "emergency":
            # Urgent patient jumps to index 0 (O(n) on list; O(1) with deque.appendleft).
            waiting.insert(0, action[1])
        elif op == "cancel":
            # Remove the patient only if they are currently in the waiting list.
            patient = action[1]
            if patient in waiting:
                waiting.remove(patient)
        elif op == "next":
            # Serve the front patient if anyone is waiting.
            # Note: list.pop(0) is O(n) because elements shift left;
            # collections.deque.popleft() does this in O(1) time.
            if waiting:
                served.append(waiting.pop(0))
        else:
            raise ValueError(f"Unknown OPD queue action: {op!r}")

    return served, waiting


if __name__ == "__main__":
    sample_actions: list[Action] = [
        ("register", "Ravi"),
        ("register", "Meena"),
        ("emergency", "Kiran"),
        ("next",),
        ("cancel", "Meena"),
        ("next",),
    ]
    served_patients, waiting_patients = process_opd_queue(sample_actions)
    print(f"served = {served_patients}")
    print(f"waiting = {waiting_patients}")
