"""Patient Record package exports.

Problem:
    Expose the `Patient` dataclass at the package level.

Approach:
    Re-export `Patient` from `patient.record`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from patient.record import Patient

__all__ = ["Patient"]
