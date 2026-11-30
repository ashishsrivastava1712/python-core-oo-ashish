"""Card Fraud Velocity Detector package.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from .detector import Alert, Transaction, detect_fraud

__all__ = ["Alert", "Transaction", "detect_fraud"]
