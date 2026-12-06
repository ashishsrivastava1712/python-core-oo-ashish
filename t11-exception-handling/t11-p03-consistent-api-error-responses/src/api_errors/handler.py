"""Problem 11.3: Consistent API Error Responses — Response Mapper (Medium).

Problem:
    Map both expected `AppError` exceptions and unexpected runtime exceptions
    into a uniform `(status_code, body)` tuple while logging any chained
    `__cause__` internally and never leaking internal error text to clients.

Approach:
    1. If `exc.__cause__` is present, log it internally with `logger.error`.
    2. For any `AppError`, return `(exc.status_code, {'error': {'code': ...,
       'message': ...}})`.
    3. For any unexpected exception, log the internal error and return a safe
       generic 500 response: `(500, {'error': {'code': 'INTERNAL',
       'message': 'Internal server error'}})`.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations

import logging
from typing import Any

from api_errors.exceptions import AppError

# Server-side logger for internal diagnostics (never sent to API clients).
logger = logging.getLogger(__name__)


def to_response(exc: Exception) -> tuple[int, dict[str, Any]]:
    """Convert any exception into a safe `(http_status, json_body)` tuple.

    Args:
        exc: Raised exception to map into an API error response.

    Returns:
        Tuple of `(status_code, response_dict)` with a uniform `'error'`
        payload containing `'code'` and `'message'`.
    """
    # Log the underlying chained cause on the server for debugging.
    if exc.__cause__ is not None:
        logger.error(
            "Internal cause for %s: %r",
            type(exc).__name__,
            exc.__cause__,
        )

    # Known domain errors return their structured status, code, and message.
    if isinstance(exc, AppError):
        return (
            exc.status_code,
            {"error": {"code": exc.code, "message": exc.message}},
        )

    # Unknown errors are logged internally; clients receive a generic 500.
    logger.error("Unhandled exception: %r", exc)
    return (
        500,
        {
            "error": {
                "code": "INTERNAL",
                "message": "Internal server error",
            }
        },
    )
