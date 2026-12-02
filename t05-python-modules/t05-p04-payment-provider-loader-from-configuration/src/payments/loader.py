"""Problem 5.4: Payment Provider Loader from Configuration (Hard).

Problem:
    An application reads the payment provider name (such as ``"razorpay"`` or
    ``"stripe"``) from configuration at runtime and needs to load the matching
    provider module dynamically without hardcoding ``if/elif`` imports.

Approach:
    1. Define a custom ``ProviderNotFoundError(LookupError)`` exception for
       unknown provider names.
    2. Normalize the requested provider name and verify it against the known
       providers (``razorpay``, ``stripe``).
    3. Use ``importlib.import_module`` to load ``payments.providers.<name>``
       dynamically and return the imported module.

Author: Ashish Srivastava
Date: 03/12/2026
"""

from __future__ import annotations

import importlib
from types import ModuleType

from .providers import AVAILABLE_PROVIDERS


class ProviderNotFoundError(LookupError):
    """Raised when a configured payment provider does not exist."""


def get_provider(name: str) -> ModuleType:
    """Dynamically import and return a payment provider module by name.

    Args:
        name: Configured provider name (e.g., ``"razorpay"`` or ``"stripe"``).

    Returns:
        The imported provider module exposing ``charge(amount)``.

    Raises:
        ProviderNotFoundError: If ``name`` is not a supported provider.
    """
    # Normalize whitespace and casing so config values like 'Stripe' still work.
    normalized = name.strip().lower() if isinstance(name, str) else ""
    available_list = ", ".join(AVAILABLE_PROVIDERS)

    # Reject unknown provider names with a clear, actionable error message.
    if normalized not in AVAILABLE_PROVIDERS:
        raise ProviderNotFoundError(
            f"'{name}' not found. Available: {available_list}"
        )

    # Dynamically import the matching submodule from payments.providers.
    module_path = f"{__package__}.providers.{normalized}"
    try:
        return importlib.import_module(module_path)
    except ModuleNotFoundError as exc:
        raise ProviderNotFoundError(
            f"'{name}' not found. Available: {available_list}"
        ) from exc
