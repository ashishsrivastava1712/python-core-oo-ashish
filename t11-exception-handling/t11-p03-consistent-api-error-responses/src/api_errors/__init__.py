"""Consistent API Error Responses package exports.

Problem:
    Expose the domain exception hierarchy and `to_response` error mapper.

Approach:
    Re-export `AppError`, `UserNotFound`, `ServiceUnavailable`, and `to_response`.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from api_errors.exceptions import AppError, ServiceUnavailable, UserNotFound
from api_errors.handler import to_response

__all__ = ["AppError", "UserNotFound", "ServiceUnavailable", "to_response"]
