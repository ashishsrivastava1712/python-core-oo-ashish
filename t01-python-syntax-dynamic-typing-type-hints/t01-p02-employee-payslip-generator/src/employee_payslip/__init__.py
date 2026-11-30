"""Employee Payslip Package.

Provides strongly typed data models and functions for computing employee
earnings, provident fund deductions, and net payable salary.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

from employee_payslip.payslip import (
    PayslipSummary,
    build_payslip,
    render_payslip,
)

__all__ = [
    "PayslipSummary",
    "build_payslip",
    "render_payslip",
]
