# P04 - Escaping Class Explosion: Alerts via Composition

## Overview

This package contrasts an inheritance-driven notification hierarchy against a composition-based refactoring. Instead of defining a separate subclass for every `(Channel, Priority)` pair, `Alert` composes independent `Channel` and `Priority` collaborators at runtime while preserving exact output parity.

## Package Layout

```text
t08-p04-alerts-composition/
|-- src/
|   `-- alerts/
|       |-- __init__.py
|       |-- composition.py
|       `-- inheritance.py
|-- main.py
|-- pyproject.toml
|-- requirements.txt
`-- README.md
```

## Design Comparison

1. **Inheritance (`alerts.inheritance`)**: Requires six concrete classes (`NormalEmailAlert`, `UrgentEmailAlert`, `NormalSmsAlert`, `UrgentSmsAlert`, `NormalSlackAlert`, `UrgentSlackAlert`) under `InheritanceAlert`. Adding `C` channels and `P` priorities scales multiplicatively (`C * P`).
2. **Composition (`alerts.composition`)**: Separates transport (`EmailChannel`, `SmsChannel`, `SlackChannel`) from severity (`Normal`, `Urgent`) and pairs them inside `Alert(channel, priority)`. New transports or severities scale additively (`C + P`).

## Sample Output

```text
Inheritance results:
  SMS[URGENT]: Primary replica lag exceeded threshold
  EMAIL[NORMAL]: Nightly backup verification succeeded
  SLACK[URGENT]: Payment gateway timeout spike detected

Composition results:
  SMS[URGENT]: Primary replica lag exceeded threshold
  EMAIL[NORMAL]: Nightly backup verification succeeded
  SLACK[URGENT]: Payment gateway timeout spike detected

Behavioral parity confirmed: True
```

## Running the Program

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```
