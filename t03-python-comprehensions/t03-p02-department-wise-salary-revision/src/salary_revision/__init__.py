"""Department-wise Salary Revision package initialization.

Exports the staff record schema and dictionary comprehension payroll
revision function for computing targeted departmental raises.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from salary_revision.revision import StaffRecord, compute_revised_payroll

__all__ = ["StaffRecord", "compute_revised_payroll"]
