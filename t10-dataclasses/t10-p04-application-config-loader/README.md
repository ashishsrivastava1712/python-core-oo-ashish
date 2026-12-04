# Application Configuration Loader

## Overview

This package implements a JSON-backed configuration loader using Python dataclasses. It safely filters unknown configuration keys with warning logs, serializes settings to JSON via `asdict()`, and creates updated copies via `dataclasses.replace()` without mutating the original instance.

## Approach

- **`Config` (`src/config/models.py`)**: Declares defaults for `host`, `port`, `debug`, and an independent `tags` list via `field(default_factory=list)`.
- **`Config.from_dict()`**: Uses `dataclasses.fields()` to detect valid field names, logs a warning listing any unrecognized keys, and constructs a clean `Config` instance.
- **Serialization and Immutability-Friendly Copies**: Supports `to_json()` (`asdict()` + `json.dumps()`) and `with_overrides()` / `dataclasses.replace()` to generate modified copies while keeping the base configuration intact.

## Project Layout

```text
t10-p04-application-config-loader/
├── src/
│   └── config/
│       ├── __init__.py
│       └── models.py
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

## Sample Input

```json
{"host": "analytics.internal", "port": 6432, "tags": ["billing"], "legacy_flag": 1}
```

## Sample Output

```text
WARNING: ignoring unknown config keys: legacy_flag
Config(host='analytics.internal', port=6432, debug=False, tags=['billing'])
JSON: {"host": "analytics.internal", "port": 6432, "debug": false, "tags": ["billing"]}
Original debug unchanged: True
```
