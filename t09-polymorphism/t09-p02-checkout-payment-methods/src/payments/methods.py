"""Problem 9.2: Checkout with Card, UPI and Wallet — Payment Methods (Easy).

Problem:
    An e-commerce checkout supports multiple payment instruments (credit/debit
    card, UPI, and digital wallet). Each payment method calculates fees or
    updates its balance differently, yet the checkout engine should call all
    of them uniformly using Python's duck typing (no shared base class).

Approach:
    1. Define three independent classes — `CardPayment`, `UpiPayment`, and
       `WalletPayment` — with NO common parent class.
    2. Give every class the same `pay(amount: float) -> str` method signature.
    3. Apply each method's own rules:
       - `CardPayment`: charges a 2% processing fee.
       - `UpiPayment`: charges zero fee.
       - `WalletPayment`: verifies sufficient balance, deducts the amount,
         and reports the remaining balance (or raises `ValueError`).

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations


class CardPayment:
    """Payment method for credit or debit cards with a 2% processing fee."""

    FEE_RATE: float = 0.02

    def __init__(self, last4: str) -> None:
        """Create a card payment method using the card's last 4 digits.

        Args:
            last4: Last four digits of the card number (e.g. `'1234'`).
        """
        self.last4 = last4

    def pay(self, amount: float) -> str:
        """Charge the card and return a formatted receipt message.

        Args:
            amount: Positive transaction amount to charge.

        Returns:
            Confirmation string showing the charged amount and 2% fee.

        Raises:
            ValueError: If `amount` is not positive.
        """
        if amount <= 0:
            raise ValueError("Payment amount must be positive.")

        # Compute the 2% card processing fee.
        fee = amount * self.FEE_RATE
        return f"Card ****{self.last4} charged {amount:.2f} (fee {fee:.2f})"


class UpiPayment:
    """Payment method for UPI handles with zero transaction fee."""

    def __init__(self, upi_id: str) -> None:
        """Create a UPI payment method.

        Args:
            upi_id: Customer's UPI address (e.g. `'asha@upi'`).
        """
        self.upi_id = upi_id

    def pay(self, amount: float) -> str:
        """Process a zero-fee UPI payment and return a receipt message.

        Args:
            amount: Positive transaction amount to pay.

        Returns:
            Confirmation string showing the paid amount and 0.00 fee.

        Raises:
            ValueError: If `amount` is not positive.
        """
        if amount <= 0:
            raise ValueError("Payment amount must be positive.")

        # UPI payments have no extra processing fee.
        fee = 0.0
        return f"UPI {self.upi_id} paid {amount:.2f} (fee {fee:.2f})"


class WalletPayment:
    """Prepaid digital wallet that debits from an available balance."""

    def __init__(self, balance: float) -> None:
        """Create a wallet initialized with a non-negative balance.

        Args:
            balance: Starting balance available in the wallet.

        Raises:
            ValueError: If `balance` is negative.
        """
        if balance < 0:
            raise ValueError("Initial wallet balance cannot be negative.")
        self.balance = float(balance)

    def pay(self, amount: float) -> str:
        """Debit `amount` from the wallet and return a receipt message.

        Args:
            amount: Positive transaction amount to debit.

        Returns:
            Confirmation string showing debited amount and remaining balance.

        Raises:
            ValueError: If `amount` is not positive or exceeds wallet balance.
        """
        if amount <= 0:
            raise ValueError("Payment amount must be positive.")
        if amount > self.balance:
            raise ValueError(
                f"Insufficient wallet balance: needed {amount:.2f}, "
                f"available {self.balance:.2f}"
            )

        # Deduct the payment from the stored balance.
        self.balance -= amount
        return (
            f"Wallet debited {amount:.2f} "
            f"(balance left {self.balance:.2f})"
        )
