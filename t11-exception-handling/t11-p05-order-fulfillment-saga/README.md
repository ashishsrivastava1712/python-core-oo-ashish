# T11-P05: Order Fulfillment Saga with Rollback

## Problem Statement

Orchestrate a multi-step order fulfillment workflow (inventory reservation,
payment capture, courier dispatch) so that any mid-workflow failure triggers
reverse-order compensating transactions for completed steps without allowing a
single failing compensation to abort remaining rollbacks.

## Approach

- Model each workflow step as an immutable `SagaStage` dataclass pairing a
  forward `execute` callable with a `compensate` rollback callable.
- Record every completed stage in order and write an audit entry for each
  outcome.
- On the first forward failure, iterate `reversed(completed_stages)` and wrap
  every compensation call in its own `try/except` block so rollback errors are
  logged and isolated.

## Project Layout

```text
t11-p05-order-fulfillment-saga/
├── src/
│   └── saga/
│       ├── __init__.py
│       └── runner.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Usage

```powershell
$env:PYTHONPATH = "src"
python main.py
```

### Sample Output

```text
Scenario 1: Clean reverse-order rollback
  reserve_inventory:ok
  capture_payment:ok
  schedule_courier:FAILED (no courier slots available)
  capture_payment:rollback:ok
  reserve_inventory:rollback:ok

Scenario 2: Rollback isolation when one compensation fails
  reserve_inventory:ok
  capture_payment:ok
  schedule_courier:FAILED (no courier slots available)
  capture_payment:rollback:FAILED (refund gateway unreachable)
  reserve_inventory:rollback:ok
```
