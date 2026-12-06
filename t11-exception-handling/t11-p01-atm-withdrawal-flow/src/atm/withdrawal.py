"""Problem 11.1: ATM Withdrawal Flow — Withdrawal Logic (Easy).

Problem:
    An ATM accepts raw text input for a withdrawal amount against an account
    balance. Non-numeric input must be caught gracefully without crashing,
    and withdrawal checks should run only when parsing succeeds (`try / except / else`).

Approach:
    1. Keep the `try` block tightly scoped to parsing `int(user_input.strip())`.
    2. Catch `ValueError` in `except` and return `"Please enter a valid number"`.
    3. Use the `else` block (which runs only if `int()` succeeded) to validate
       positive amounts, check sufficient funds, deduct the withdrawal, and
       return the updated balance and status message.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations


def atm_withdraw(balance: int, user_input: str) -> tuple[int, str]:
    """Attempt an ATM withdrawal from `balance` using raw `user_input`.

    Args:
        balance: Current available account balance.
        user_input: Raw text entered by the user at the ATM keypad.

    Returns:
        A tuple `(updated_balance, message)` describing the outcome.
    """
    # Keep the try block minimal: only wrap the string-to-int conversion.
    try:
        amount = int(user_input.strip())
    except ValueError:
        return balance, "Please enter a valid number"
    else:
        # Runs only when parsing succeeded with no ValueError.
        if amount <= 0:
            return balance, "Withdrawal amount must be positive"
        if amount > balance:
            return balance, f"Insufficient funds. Balance: {balance}"

        # Deduct the requested amount and report the remaining balance.
        new_balance = balance - amount
        return new_balance, f"Dispensed {amount}. Balance: {new_balance}"
