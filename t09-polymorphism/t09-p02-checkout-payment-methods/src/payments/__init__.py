"""Checkout Payment Methods package exports.

Problem:
    Expose the duck-typed payment methods and checkout runner cleanly.

Approach:
    Re-export `CardPayment`, `UpiPayment`, `WalletPayment`, and `checkout`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from payments.checkout import checkout
from payments.methods import CardPayment, UpiPayment, WalletPayment

__all__ = ["CardPayment", "UpiPayment", "WalletPayment", "checkout"]
