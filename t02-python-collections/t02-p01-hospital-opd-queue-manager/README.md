# Hospital OPD Queue Manager

## Problem Overview

A hospital outpatient department (OPD) desk tracks incoming patients in arrival order while allowing urgent emergency arrivals to move straight to the front of the line. Patients can also cancel their registration before being called.

This package implements a list-backed queue processor that replays desk operations and reports both the served history and the remaining waiting line.

## Supported Operations

- `("register", name)` — adds a patient to the end of the waiting list.
- `("emergency", name)` — inserts a patient at index `0` so they are seen first.
- `("cancel", name)` — removes the patient from the waiting list if present.
- `("next",)` — serves the patient at the front of the queue and appends them to the served list.

## Approach and Complexity Notes

The waiting queue is represented as a Python `list[str]`. Appending regular arrivals with `append()` runs in amortized O(1) time, whereas `insert(0, ...)`, `pop(0)`, and `remove(...)` run in O(n) time because subsequent list elements shift in memory. For high-throughput production queues, `collections.deque` avoids front-removal shifting overhead.

## Sample Usage

```python
from hospital_queue import run_opd_queue

events = [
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

result = run_opd_queue(events)
# result["served"]  -> ['Rohan', 'Ananya', 'Neha']
# result["waiting"] -> ['Kavita']
```

## Running the Demo

```powershell
python t02-p01-hospital-opd-queue-manager/src/hospital_queue/queue_manager.py
```
