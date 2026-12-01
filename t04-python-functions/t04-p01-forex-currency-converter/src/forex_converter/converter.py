"""Forex Currency Converter (Topic 4.1 - Easy).

Problem:
    Build a flexible currency conversion function that demonstrates default
    parameters, avoiding mutable default arguments (``rates=None``), and
    keyword-only arguments (``*, fee_pct=0.0``).
    Default USD -> INR rate is ``83.0``, and ``fee_pct`` deducts a service
    fee percentage from the converted amount.

Approach:
    1. Validate that ``amount >= 0`` and ``0 <= fee_pct <= 100``.
    2. Use ``rates=None`` as the default parameter and fall back to a default
       rate dictionary inside the function body (avoiding the mutable default
       argument pitfall).
    3. Look up ``(from_cur, to_cur)`` in the rate table (or return ``1.0``
       when converting a currency to itself).
    4. Multiply by the exchange rate, subtract ``fee_pct%``, and round to
       2 decimal places.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

DEFAULT_RATES: dict[tuple[str, str], float] = {
    ("USD", "INR"): 83.0,
    ("EUR", "INR"): 90.0,
    ("GBP", "INR"): 105.0,
}


def convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: dict[tuple[str, str], float] | None = None,
    *,
    fee_pct: float = 0.0,
) -> float:
    """Convert an amount between currencies and deduct an optional fee.

    Args:
        amount: Monetary amount to convert (must be >= 0).
        from_cur: Source 3-letter currency code (default ``"USD"``).
        to_cur: Target 3-letter currency code (default ``"INR"``).
        rates: Optional mapping of ``(from_cur, to_cur) -> rate``. Defaults to
            ``DEFAULT_RATES`` when ``None``.
        fee_pct: Keyword-only service fee percentage in ``[0, 100]``
            (default ``0.0``).

    Returns:
        Net converted amount rounded to 2 decimal places.

    Raises:
        ValueError: If ``amount`` is negative, ``fee_pct`` is out of range, or
            the currency pair is missing from the rate table.
    """
    if amount < 0:
        raise ValueError(f"Amount cannot be negative, got {amount}.")
    if not (0.0 <= fee_pct <= 100.0):
        raise ValueError(f"fee_pct must be between 0 and 100, got {fee_pct}.")

    # Use DEFAULT_RATES only when caller did not pass a custom rates dict.
    rate_table = DEFAULT_RATES if rates is None else rates

    # Normalize currency codes to uppercase for consistent lookups.
    src = from_cur.upper()
    dst = to_cur.upper()

    if src == dst:
        rate = 1.0
    elif (src, dst) in rate_table:
        rate = rate_table[(src, dst)]
    elif (dst, src) in rate_table:
        # Support automatic reverse lookup when the inverse pair is available.
        rate = 1.0 / rate_table[(dst, src)]
    else:
        raise ValueError(f"No exchange rate available for {src} -> {dst}.")

    # Convert and deduct the percentage fee (e.g., 1.5% fee keeps 98.5%).
    gross_converted = amount * rate
    net_converted = gross_converted * (1 - fee_pct / 100)
    return round(net_converted, 2)


if __name__ == "__main__":
    print(f"{convert(100):.2f}")
    print(f"{convert(100, fee_pct=1.5):.2f}")
