# T06-P01 - New Developer Onboarding Environment

## Overview

This exercise walks through setting up an isolated Python virtual environment for a new developer workstation and installing the `requests` library without altering the global Python interpreter.

## Objectives

- Create a project-scoped virtual environment with `python -m venv`.
- Activate the environment inside PowerShell.
- Install `requests` using `python -m pip`.
- Confirm the active interpreter path and installed package list.
- Exclude `.venv/` and bytecode artifacts from version control via `.gitignore`.

## Workflow Commands

```powershell
# 1. Create and activate the isolated virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install the project dependency
python -m pip install requests==2.34.2

# 3. Inspect interpreter location, pip version, and installed packages
python -c "import sys; print(sys.executable)"
python -m pip --version
python -m pip list
```

## Verification Summary

- Active interpreter resolves inside `.venv\Scripts\python.exe` rather than the system installation.
- `requests==2.34.2` and its transitive dependencies (`certifi`, `charset-normalizer`, `idna`, `urllib3`) are listed only inside the project environment.
- `.gitignore` prevents committing `.venv/` or compiled bytecode files.

## Skills Practiced

- Project-level dependency isolation with `venv`
- Interpreter path verification using `sys.executable`
- Standard package installation and inspection with `pip`

## Author

Ashish Srivastava
Date: 03/12/2026
