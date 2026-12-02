# T06-P03 - Separating Runtime and Developer Dependencies

## Overview

Production containers grow unnecessarily large when testing, linting, and static-analysis tools are bundled alongside application packages. This exercise configures `pyproject.toml` so runtime dependencies and developer tooling stay strictly separated through optional extras.

## Layout

```text
t06-p03-separating-runtime-and-developer-dependencies/
├── pyproject.toml
├── dependency_separation_demo.egg-info/
└── README.md
```

## Dependency Groups

- **Runtime (`[project].dependencies`)**: `requests`
- **Developer extras (`[project.optional-dependencies].dev`)**: `pytest`, `ruff`, `mypy`

## Setup and Verification

Create and activate an isolated Python 3.11+ environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 1. Runtime-Only Install (Production Profile)

```powershell
python -m pip install .
(python -m pip list --format=freeze | Select-String -Pattern "^pytest==").Count
```

Expected count: `0` (only `requests` and its runtime dependencies are installed).

### 2. Full Developer Install (Local / CI Profile)

```powershell
python -m pip install ".[dev]"
(python -m pip list --format=freeze | Select-String -Pattern "^pytest==").Count
```

Expected count: `1` (`pytest`, `ruff`, and `mypy` are installed via the `dev` extra).

## Verification Matrix

| Install Mode | Command | `pytest` Installed |
|---|---|---:|
| Runtime only | `python -m pip install .` | 0 |
| Runtime + Dev extras | `python -m pip install ".[dev]"` | 1 |

## Skills Practiced

- Structuring PEP 621 project metadata in `pyproject.toml`
- Declaring optional dependency extras for developer tooling
- Keeping production deployment images minimal and clean

## Author

Ashish Srivastava
Date: 03/12/2026
