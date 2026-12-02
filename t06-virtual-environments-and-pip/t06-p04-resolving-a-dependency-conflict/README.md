# T06-P04 - Resolving a Dependency Conflict

## Overview

When two internal SDKs pin contradictory major versions of the same transitive library, silent `--no-deps` installs leave a broken environment that fails at runtime. This exercise builds two local packages (`legacy-sdk` and `modern-sdk`), reproduces an incompatible `urllib3` graph, detects it with `pip check`, and resolves it properly through a coordinated package upgrade and a `constraints.txt` boundary.

## Directory Layout

```text
t06-p04-resolving-a-dependency-conflict/
├── legacy-sdk/
│   ├── legacy.py
│   ├── pyproject.toml
│   ├── build/lib/legacy.py
│   └── legacy_sdk.egg-info/
├── modern-sdk/
│   ├── modern.py
│   ├── pyproject.toml
│   ├── build/lib/modern.py
│   └── modern_sdk.egg-info/
├── constraints.txt
└── README.md
```

## Conflicting Initial Requirements

| Local Package | Initial Version | Required `urllib3` Range |
|---|---|---|
| `legacy-sdk` | `1.0` | `urllib3<2` |
| `modern-sdk` | `1.0` | `urllib3>=2` |

No single `urllib3` release can satisfy both `<2` and `>=2` simultaneously.

## Reproducing the Broken Graph

```powershell
# Install a 1.x release of urllib3
python -m pip install "urllib3==1.26.18"

# Force-install both local SDKs without dependency resolution
python -m pip install --no-deps .\legacy-sdk
python -m pip install --no-deps .\modern-sdk

# Detect the incompatibility
python -m pip check
```

`pip check` reports that `modern-sdk 1.0` requires `urllib3>=2`, while `urllib3 1.26.18` is installed.

## Resolution Workflow

1. Bump `legacy-sdk` to version `1.1` and migrate its dependency specification to `urllib3>=2`.
2. Record the shared major-version policy in `constraints.txt`:

```text
urllib3>=2,<3
```

3. Upgrade `urllib3` under the constraint file and reinstall the updated `legacy-sdk`:

```powershell
python -m pip install -c constraints.txt --upgrade "urllib3>=2,<3"
python -m pip install --no-deps --upgrade .\legacy-sdk
```

4. Re-run the consistency check:

```powershell
python -m pip check
```

Expected output:

```text
No broken requirements found.
```

## Key Takeaways

- Constraint files (`-c constraints.txt`) restrict candidate versions during resolution; they cannot make genuinely contradictory package metadata compatible.
- Always run `python -m pip check` in CI to catch broken dependency graphs early.
- Resolving real conflicts requires aligning or upgrading the incompatible package metadata.

## Author

Ashish Srivastava
Date: 03/12/2026
