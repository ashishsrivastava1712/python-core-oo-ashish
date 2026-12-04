# Event-Sourced Account with Typed Events

## Overview

This package implements an event-sourced bank account ledger using typed Python dataclasses. Deposits and withdrawals are captured as immutable events, round-tripped through JSON via a type registry, and replayed using structural pattern matching to derive the account balance.

## Approach

- **`Deposited` and `Withdrawn` (`src/bank/events.py`)**: Declared with `@dataclass(frozen=True, slots=True, kw_only=True)` for immutability, compact memory layout, and explicit keyword construction, with `__post_init__` checks for non-empty account IDs and positive integer amounts.
- **Registry Serialization**: `to_dict()` emits a JSON-ready dictionary tagged with `"type"`, while `from_dict()` resolves the class through `EVENT_REGISTRY` and raises `UnknownEventError` for unrecognized event types.
- **Replay Engine**: `replay()` folds across a sequence of typed events with Python `match`/`case` dispatch to compute the current balance.

## Project Layout

```text
t10-p05-event-sourced-account/
├── src/
│   └── bank/
│       ├── __init__.py
│       └── events.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Usage

Interactive mode:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Non-interactive demonstration mode:

```powershell
$env:PYTHONPATH = "src"
python main.py --demo
```

## Example Interaction

```text
Enter account ID: ACCT-77
Enter number of events: 2

Event 1
Enter event type (deposit/withdraw): deposit
Enter amount: 1200

Event 2
Enter event type (deposit/withdraw): withdraw
Enter amount: 350

Balance: 850
```
