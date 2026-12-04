# Patient Record with Safe Defaults

## Overview

This package demonstrates how Python dataclasses avoid shared mutable state by declaring mutable fields with `field(default_factory=list)`. Each `Patient` instance receives its own independent allergy list.

## Approach

- **`Patient` (`src/patient/record.py`)**: Stores `name`, `age`, and an `allergies: list[str]` field initialized via `field(default_factory=list)`. Validates non-empty names and non-negative ages in `__post_init__` and provides a `record_allergy` helper for normalized, duplicate-free updates.
- **Isolation Check (`main.py`)**: Instantiates two `Patient` records with default allergy lists, updates one, and verifies the second remains empty and distinct in memory.

## Project Layout

```text
t10-p02-patient-record-safe-defaults/
├── src/
│   └── patient/
│       ├── __init__.py
│       └── record.py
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

## Sample Output

```text
Patient(name='Meera Nair', age=29, allergies=['amoxicillin', 'peanuts'])
[]
Distinct allergy lists: True
```
