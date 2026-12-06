"""Bulk Customer Import package exports.

Problem:
    Expose `validate_customer`, `validate_batch`, and `process_import`.

Approach:
    Re-export public functions from `customer_import.processor`.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from customer_import.processor import (
    process_import,
    validate_batch,
    validate_customer,
)

__all__ = ["validate_customer", "validate_batch", "process_import"]
