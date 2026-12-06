"""Problem 11.3: Consistent API Error Responses — Domain Exceptions (Medium).

Problem:
    A backend REST API should convert domain errors into consistent JSON error
    envelopes with HTTP status codes, machine-readable error codes, and safe
    user-facing messages — without leaking internal tracebacks or secrets.

Approach:
    1. Define a base `AppError(Exception)` carrying `status_code`, `code`, and
       `message`.
    2. Define `UserNotFound(user_id)` returning HTTP 404, `'USER_NOT_FOUND'`,
       and `'User {user_id} not found'`.
    3. Define `ServiceUnavailable(service_name)` returning HTTP 503,
       `'SERVICE_UNAVAILABLE'`, and `'{service_name} is unavailable'`.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations


class AppError(Exception):
    """Base domain exception carrying structured HTTP error metadata."""

    def __init__(self, status_code: int, code: str, message: str) -> None:
        """Initialize an application error.

        Args:
            status_code: HTTP status code (e.g., 404, 503).
            code: Stable machine-readable error code (e.g., `'USER_NOT_FOUND'`).
            message: Safe client-facing error message.
        """
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.message = message


class UserNotFound(AppError):
    """Raised when a requested user ID does not exist (HTTP 404)."""

    def __init__(self, user_id: int | str) -> None:
        """Create a 404 error for the missing `user_id`."""
        super().__init__(
            status_code=404,
            code="USER_NOT_FOUND",
            message=f"User {user_id} not found",
        )


class ServiceUnavailable(AppError):
    """Raised when a downstream dependency is unreachable (HTTP 503)."""

    def __init__(self, service_name: str) -> None:
        """Create a 503 error for the unavailable `service_name`."""
        super().__init__(
            status_code=503,
            code="SERVICE_UNAVAILABLE",
            message=f"{service_name} is unavailable",
        )
