# T06-P05 - Supply Chain Security Audit and Hash-Locked Install

## Overview

This exercise establishes a supply-chain security baseline for Python projects by auditing dependencies against vulnerability advisories with `pip-audit`, compiling a SHA-256 hash-locked manifest with `pip-compile`, installing packages with `--require-hashes`, and automating checks in GitHub Actions.

## Layout

```text
t06-p05-supply-chain-security-audit-and-hash-locked-install/
├── .github/workflows/security-audit.yml
├── requirements.in
├── requirements.lock
└── README.md
```

## Workflow Steps

### 1. Declare Direct Dependencies

Record top-level requirements in `requirements.in`:

```text
requests
```

### 2. Install Tooling and Audit Environment

```powershell
python -m pip install pip-audit pip-tools
pip-audit
```

Expected output:

```text
No known vulnerabilities found
```

### 3. Generate SHA-256 Hash-Locked Manifest

```powershell
pip-compile --generate-hashes --output-file=requirements.lock requirements.in
```

The resulting `requirements.lock` pins every direct and transitive package along with `--hash=sha256:...` digests.

### 4. Perform Hash-Verified Installation

```powershell
python -m venv .venv-locked
.\.venv-locked\Scripts\Activate.ps1
python -m pip install --require-hashes -r requirements.lock
```

### 5. Validate Graph Integrity and Locked Vulnerabilities

```powershell
python -m pip check
pip-audit -r requirements.lock
```

Both commands confirm zero broken dependencies and zero known vulnerabilities.

### 6. Automate Audits in CI

`.github/workflows/security-audit.yml` runs `pip-audit -r requirements.lock` on pushes and pull requests targeting `main` and `develop`.

## Skills Practiced

- Vulnerability scanning with `pip-audit`
- Generating cryptographic lockfiles via `pip-tools` (`pip-compile --generate-hashes`)
- Enforcing artifact integrity with `pip install --require-hashes`
- Automating dependency security gates in CI workflows

## Author

Ashish Srivastava
Date: 03/12/2026
