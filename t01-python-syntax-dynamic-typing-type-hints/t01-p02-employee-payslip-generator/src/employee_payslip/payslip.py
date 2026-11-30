"""Employee Payslip Generator.

Computes an itemized monthly payslip from an employee's basic salary,
House Rent Allowance (HRA) percentage, and Provident Fund (PF) deduction
percentage. Uses Decimal arithmetic to avoid floating-point rounding drift.

Author: Ashish Srivastava
Date: 30/11/2026
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

HUNDRED: Decimal = Decimal("100")
PAISE_PRECISION: Decimal = Decimal("0.01")


@dataclass(frozen=True)
class PayslipSummary:
    """Immutable salary breakdown for a single employee."""

    employee_name: str
    basic_salary: Decimal
    hra_amount: Decimal
    gross_salary: Decimal
    pf_deduction: Decimal
    net_pay: Decimal


def _round_currency(value: Decimal) -> Decimal:
    """Quantize a Decimal amount to two decimal places using half-up rounding."""
    return value.quantize(PAISE_PRECISION, rounding=ROUND_HALF_UP)


def build_payslip(
    employee_name: str,
    basic_salary: Decimal,
    hra_percent: Decimal,
    pf_percent: Decimal,
) -> PayslipSummary:
    """Compute gross salary, PF deduction, and net pay for an employee.

    Args:
        employee_name: Full name of the employee.
        basic_salary: Monthly basic pay amount (must be non-negative).
        hra_percent: HRA rate expressed as a percentage of basic salary.
        pf_percent: PF deduction rate applied strictly on basic salary.

    Returns:
        A PayslipSummary instance containing rounded monetary figures.

    Raises:
        ValueError: If the employee name is blank or any numeric input is out of bounds.
    """
    cleaned_name = employee_name.strip()
    if not cleaned_name:
        raise ValueError("Employee name cannot be empty.")
    if basic_salary < Decimal("0"):
        raise ValueError("Basic salary cannot be negative.")
    if hra_percent < Decimal("0"):
        raise ValueError("HRA percentage cannot be negative.")
    if pf_percent < Decimal("0") or pf_percent > HUNDRED:
        raise ValueError("PF percentage must be between 0 and 100.")

    # Compute allowance and deduction strictly against basic salary.
    rounded_basic = _round_currency(basic_salary)
    hra_amount = _round_currency((basic_salary * hra_percent) / HUNDRED)
    gross_salary = _round_currency(rounded_basic + hra_amount)
    pf_deduction = _round_currency((basic_salary * pf_percent) / HUNDRED)
    net_pay = _round_currency(gross_salary - pf_deduction)

    return PayslipSummary(
        employee_name=cleaned_name,
        basic_salary=rounded_basic,
        hra_amount=hra_amount,
        gross_salary=gross_salary,
        pf_deduction=pf_deduction,
        net_pay=net_pay,
    )


def render_payslip(summary: PayslipSummary) -> str:
    """Format a PayslipSummary into an aligned text report.

    Args:
        summary: Computed salary breakdown.

    Returns:
        Multi-line string suitable for terminal display.
    """
    return "\n".join(
        [
            f"Employee : {summary.employee_name}",
            f"Basic    : {summary.basic_salary:.2f}",
            f"HRA      : {summary.hra_amount:.2f}",
            f"Gross    : {summary.gross_salary:.2f}",
            f"PF       : {summary.pf_deduction:.2f}",
            f"Net pay  : {summary.net_pay:.2f}",
        ]
    )


def _read_decimal_prompt(prompt_text: str) -> Decimal:
    """Read and parse a Decimal value from standard input."""
    raw_text = input(prompt_text).strip()
    try:
        return Decimal(raw_text)
    except InvalidOperation as exc:
        raise ValueError(f"Expected a valid numeric value, got {raw_text!r}.") from exc


def run_payslip_cli() -> None:
    """Collect salary inputs from the console and print the formatted payslip."""
    try:
        emp_name = input("Employee name: ")
        basic = _read_decimal_prompt("Basic salary: ")
        hra_rate = _read_decimal_prompt("HRA percentage: ")
        pf_rate = _read_decimal_prompt("PF percentage: ")
        payslip = build_payslip(emp_name, basic, hra_rate, pf_rate)
    except ValueError as exc:
        print(f"Input error: {exc}")
        return

    print()
    print(render_payslip(payslip))


if __name__ == "__main__":
    run_payslip_cli()
