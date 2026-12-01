# T05-P01: Signup Form Validators Module

## Overview
Multiple web applications within an organization often reimplement email and password checks independently, leading to inconsistent rules and duplicated bugs. This package centralizes credential validation in a single shared module that any registration workflow can import.

## Module Structure
- `src/signup_validator/validators.py`: Defines `is_valid_email(text)` and `is_strong_password(text)`.
- `src/signup_validator/signup.py`: Imports the validator functions and exposes `signup(email, password)` along with a runnable demonstration CLI.
- `src/signup_validator/__init__.py`: Re-exports the public package API.

## Validation Rules
- **Email**: Non-empty local part, single `@`, valid domain labels without consecutive dots, and an alphabetic top-level domain of at least 2 characters.
- **Password**: At least 8 characters containing at least one uppercase letter, one numeric digit, and one non-whitespace symbol.

## Example Usage
```python
from signup_validator import signup

signup("meera.nair@cloudworks.in", "Orbit#2026")
# {'ok': True, 'errors': []}

signup("not-an-email", "abc")
# {'ok': False, 'errors': ['invalid_email', 'weak_password']}
```

## Running the Demo
From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python -m signup_validator.signup
```
