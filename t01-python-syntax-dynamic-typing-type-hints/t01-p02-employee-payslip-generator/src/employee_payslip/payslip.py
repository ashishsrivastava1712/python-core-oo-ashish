"""Employee Payslip Generator (Topic 1.2 - Easy).

Problem:
    Generate a neatly formatted monthly payslip for an employee given their
    name, basic salary, HRA percentage, and PF deduction percentage.
    Payroll rules:
      - HRA = basic * (hra_pct / 100)
      - Gross = basic + HRA
      - PF = basic * (pf_pct / 100)  (PF is deducted on basic salary only)
      - Net pay = Gross - PF

Approach:
    1. Validate that basic salary and percentages are non-negative.
    2. Compute HRA, gross salary, PF deduction (on basic only), and net pay.
    3. Format the payslip lines with aligned colons and two decimal places.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations


def generate_payslip(
    name: str,
    basic: float,
    hra_pct: float,
    pf_pct: float,
) -> str:
    """Compute salary components and return an aligned payslip string.

    Args:
        name: Employee name.
        basic: Monthly basic salary (must be >= 0).
        hra_pct: House Rent Allowance percentage of basic salary (must be >= 0).
        pf_pct: Provident Fund deduction percentage of basic salary (must be >= 0).

    Returns:
        Formatted multi-line payslip with Employee, Gross, PF, and Net pay.

    Raises:
        ValueError: If ``basic``, ``hra_pct``, or ``pf_pct`` is negative.
    """
    # Ensure monetary inputs and percentages are non-negative.
    if basic < 0 or hra_pct < 0 or pf_pct < 0:
        raise ValueError("Basic salary, HRA %, and PF % must be non-negative.")

    # Step 1: Compute HRA as a percentage of basic salary.
    hra = basic * (hra_pct / 100)

    # Step 2: Gross salary is basic salary plus HRA.
    gross = basic + hra

    # Step 3: PF applies strictly to basic salary, never to gross.
    pf = basic * (pf_pct / 100)

    # Step 4: Net pay is gross salary minus PF deduction.
    net_pay = gross - pf

    # Return an aligned four-line summary rounded to 2 decimal places.
    return (
        f"Employee : {name}\n"
        f"Gross    : {gross:.2f}\n"
        f"PF       : {pf:.2f}\n"
        f"Net pay  : {net_pay:.2f}"
    )


if __name__ == "__main__":
    # Run the sample payslip for Asha.
    print(generate_payslip(name="Asha", basic=50000, hra_pct=40, pf_pct=12))
