"""Problem 5.1: Signup Form Validators Module — Signup Flow (Easy).

Problem:
    Process a user signup request by validating both email and password
    using the dedicated ``validators`` module and returning a structured
    status dictionary.

Approach:
    1. Import ``is_valid_email`` and ``is_strong_password`` via relative
       import from ``.validators``.
    2. Collect any failed validation keys (``'invalid_email'`` and/or
       ``'weak_password'``) in a list.
    3. Return ``{'ok': True, 'errors': []}`` when all checks pass, or
       ``{'ok': False, 'errors': [...]}`` when one or more checks fail.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

from typing import Any

# Relative import keeps this package self-contained regardless of package root.
from .validators import is_strong_password, is_valid_email


def signup(email: str, password: str) -> dict[str, Any]:
    """Validate signup credentials and return a structured result dictionary.

    Args:
        email: Email address provided by the user.
        password: Password chosen by the user.

    Returns:
        Dictionary with keys ``'ok'`` (bool) and ``'errors'`` (list of str).
    """
    # Start with an empty list and record every rule that fails.
    errors: list[str] = []

    if not is_valid_email(email):
        errors.append("invalid_email")

    if not is_strong_password(password):
        errors.append("weak_password")

    # Signup succeeds only when there are zero validation errors.
    return {"ok": len(errors) == 0, "errors": errors}


if __name__ == "__main__":
    # Demonstrate both a valid signup and an invalid signup.
    print(signup("asha@example.com", "Secure@123"))
    print(signup("bad-email", "weak"))
