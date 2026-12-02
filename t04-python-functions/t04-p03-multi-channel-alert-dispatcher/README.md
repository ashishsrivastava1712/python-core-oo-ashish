# 4.3 - Multi-Channel Alert Dispatcher

**Difficulty:** Intermediate

## Industry Scenario
An infrastructure operations team broadcasts identical incident notifications to multiple on-call engineers over channels such as SMS, email, or chat, attaching contextual metadata like region or incident ticket IDs.

## Problem Statement
Implement:

```python
notify(channel, message, *recipients, priority="normal", **metadata) -> list[dict[str, Any]]
```

Requirements:
- Return one dispatch dictionary per recipient with keys `channel`, `to`, `msg`, and `priority`.
- Copy all extra `**metadata` pairs into every dispatch record so records remain independent.
- Enforce `priority` as a keyword-only parameter defaulting to `"normal"`.
- Reject empty required strings and metadata keys that collide with reserved envelope fields.

## Design Approach
- Positional parameters (`channel`, `message`), `*recipients`, keyword-only `priority`, and `**metadata` are combined into a single expressive function signature.
- `_build_record` uses `copy.deepcopy` on metadata values so mutable payloads (such as tag lists or nested dictionaries) cannot leak mutations between recipient records.
- `_require_non_empty` normalizes whitespace and guards against blank arguments.

## Usage

Run the demonstration script:

```powershell
uv run --active python src/alert_dispatcher/dispatcher.py
```

Or import in Python:

```python
from alert_dispatcher import notify

records = notify(
    "sms",
    "Server down",
    "ops1",
    "ops2",
    priority="high",
    region="south",
)
```

## Sample Output

```text
SMS Alert Batch:
[{'channel': 'sms',
  'to': 'oncall-west-1',
  'msg': 'Primary database failover triggered',
  'priority': 'high',
  'region': 'ap-south-1',
  'incident_id': 'INC-4821'},
 {'channel': 'sms',
  'to': 'oncall-west-2',
  'msg': 'Primary database failover triggered',
  'priority': 'high',
  'region': 'ap-south-1',
  'incident_id': 'INC-4821'}]

Email Alert Batch:
[{'channel': 'email',
  'to': 'sre-digest@example.com',
  'msg': 'Nightly backup completed',
  'priority': 'normal',
  'service': 'ledger-db'}]
```
