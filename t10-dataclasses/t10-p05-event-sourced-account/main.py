"""Problem 10.5: Event-Sourced Account with Typed Events — Main Demo (Hard).

Problem:
    Demonstrate creating typed `Deposited` and `Withdrawn` events,
    round-tripping them through `to_dict` / `from_dict`, and replaying them
    to compute the account balance.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Create a 500 deposit and 200 withdrawal on account `'A1'`.
    3. Serialize with `to_dict`, rebuild with `from_dict`, and print the
       replayed balance (`300`) and serialized event list.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from bank import Deposited, Withdrawn, from_dict, replay, to_dict


def main() -> None:
    """Run the event-sourced account replay and serialization demo."""
    # Construct immutable, slotted, keyword-only account events.
    events = [
        Deposited(account_id="A1", amount=500),
        Withdrawn(account_id="A1", amount=200),
    ]

    # Round-trip events through dict serialization and deserialization.
    serialized = [to_dict(event) for event in events]
    rebuilt_events = [from_dict(record) for record in serialized]

    # Print final replayed balance and serialized event dictionaries.
    print(replay(rebuilt_events))
    print(serialized)


if __name__ == "__main__":
    main()
