# T06-P02 - Reproducible Build for Deployment

## Overview

This exercise demonstrates how to capture an exact dependency snapshot with `pip freeze` and recreate an identical environment from scratch for reliable deployments.

## Objectives

- Export all installed packages and pinned versions from the source environment into `requirements.txt`.
- Provision a clean second virtual environment (`.venv2`).
- Install every pinned dependency from `requirements.txt`.
- Diff the sorted package manifests (`original.txt` and `rebuilt.txt`) to verify byte-for-byte parity.

## Workflow Commands

```powershell
# Freeze dependencies from the source environment
python -m pip freeze | Set-Content -Encoding utf8 requirements.txt

# Create and activate a clean second virtual environment
python -m venv .venv2
.\.venv2\Scripts\Activate.ps1

# Install exact versions from the frozen manifest
python -m pip install -r requirements.txt
```

## Parity Verification

```powershell
.\.venv\Scripts\python.exe -m pip freeze | Sort-Object | Set-Content -Encoding utf8 original.txt
.\.venv2\Scripts\python.exe -m pip freeze | Sort-Object | Set-Content -Encoding utf8 rebuilt.txt

Compare-Object (Get-Content original.txt) (Get-Content rebuilt.txt)
```

## Verification Result

`Compare-Object` returns empty output, confirming that both `original.txt` and `rebuilt.txt` hold the exact same five packages and version pins (`certifi`, `charset-normalizer`, `idna`, `requests`, `urllib3`).

## Skills Practiced

- Pinning direct and transitive dependencies for repeatable builds
- Rebuilding clean environments from `requirements.txt`
- Auditing environment parity before shipping to staging or production

## Author

Ashish Srivastava
Date: 03/12/2026
