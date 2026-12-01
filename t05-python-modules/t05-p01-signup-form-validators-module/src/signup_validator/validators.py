"""Problem 5.1: Signup Form Validators Module (Easy).

Problem:
    A web application needs reusable validation functions for user signup
    forms so that email format checks and password strength rules live in
    one clean module rather than being duplicated across endpoints.

Approach:
    1. Implement ``is_valid_email`` using simple string checks (no spaces,
       single ``@``, non-empty local part, and a dotted domain with a valid
       top-level domain).
    2. Implement ``is_strong_password`` checking four rules: minimum length
       of 8 characters, at least one uppercase letter, at least one digit,
       and at least one symbol.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

MIN_PASSWORD_LENGTH: int = 8


def is_valid_email(text: str) -> bool:
    """Return True if ``text`` looks like a valid email address.

    Args:
        text: Candidate email string entered by the user.

    Returns:
        True when ``text`` has a valid ``local@domain.tld`` shape, else False.
    """
    # Reject non-strings, empty strings, or emails containing whitespace.
    if not isinstance(text, str) or not text or any(ch.isspace() for ch in text):
        return False

    # A valid email must contain exactly one '@' separating local and domain.
    if text.count("@") != 1:
        return False

    local_part, domain_part = text.split("@")

    # Both the username (local part) and the domain must be non-empty.
    if not local_part or not domain_part or "." not in domain_part:
        return False

    # Every dot-separated label in the domain must be non-empty (no '..').
    labels = domain_part.split(".")
    if any(not label for label in labels):
        return False

    # The top-level domain (e.g., 'com', 'in') should be at least 2 letters.
    tld = labels[-1]
    return len(tld) >= 2 and tld.isalpha()


def is_strong_password(text: str) -> bool:
    """Return True if ``text`` meets all password strength requirements.

    A strong password has:
    - at least 8 characters
    - at least 1 uppercase letter
    - at least 1 digit
    - at least 1 symbol (non-alphanumeric, non-whitespace character)

    Args:
        text: Candidate password string entered by the user.

    Returns:
        True if all four rules pass, otherwise False.
    """
    # Ensure we received a string that meets the minimum length.
    if not isinstance(text, str) or len(text) < MIN_PASSWORD_LENGTH:
        return False

    # Check each required character category using simple generator expressions.
    has_upper = any(ch.isupper() for ch in text)
    has_digit = any(ch.isdigit() for ch in text)
    has_symbol = any(not ch.isalnum() and not ch.isspace() for ch in text)

    return has_upper and has_digit and has_symbol
