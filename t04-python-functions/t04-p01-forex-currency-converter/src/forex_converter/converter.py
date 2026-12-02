"""Forex Currency Converter.

Converts monetary amounts between currencies using an exchange-rate lookup
table anchored to USD, then optionally deducts a partner service fee supplied
as a keyword-only percentage argument. Demonstrates default parameter values,
keyword-only parameters, validation, and modular helper design.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from collections.abc import Mapping

# Reference exchange rates expressed as units of each currency per 1.00 USD.
DEFAULT_USD_RATES: Mapping[str, float] = {
    "USD": 1.0,
    "INR": 83.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 150.5,
    "AUD": 1.53,
}


def _lookup_rate(currency_code: str, rate_table: Mapping[str, float]) -> float:
    """Return a validated positive rate for the normalized currency code."""
    normalized = currency_code.strip().upper()
    if normalized not in rate_table:
        supported = ", ".join(sorted(rate_table))
        raise ValueError(
            f"Unsupported currency code '{currency_code}'. Supported: {supported}"
        )

    rate_value = float(rate_table[normalized])
    if rate_value <= 0.0:
        raise ValueError(
            f"Exchange rate for '{normalized}' must be positive, got {rate_value}."
        )
    return rate_value


def convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: Mapping[str, float] | None = None,
    *,
    fee_pct: float = 0.0,
) -> float:
    """Convert an amount from one currency to another with an optional service fee.

    Args:
        amount: Non-negative monetary amount in the source currency.
        from_cur: Three-letter ISO code of the source currency. Defaults to ``"USD"``.
        to_cur: Three-letter ISO code of the target currency. Defaults to ``"INR"``.
        rates: Optional custom mapping of currency codes to units per 1 USD.
            When omitted, ``DEFAULT_USD_RATES`` is used.
        fee_pct: Keyword-only partner fee percentage deducted from the converted
            total (must be between 0 and 100 inclusive).

    Returns:
        Net converted amount rounded to 2 decimal places.

    Raises:
        ValueError: If ``amount`` is negative, ``fee_pct`` is outside ``[0, 100]``,
            or either currency code is missing/non-positive in the rate table.
    """
    # Validate numeric bounds before looking up rates.
    if amount < 0.0:
        raise ValueError(f"Amount must be non-negative, got {amount}.")
    if not 0.0 <= fee_pct <= 100.0:
        raise ValueError(
            f"Fee percentage must be between 0 and 100, got {fee_pct}."
        )

    # Normalize custom rate keys so callers may supply lowercase codes safely.
    active_table: Mapping[str, float] = (
        DEFAULT_USD_RATES
        if rates is None
        else {code.strip().upper(): val for code, val in rates.items()}
    )

    source_rate = _lookup_rate(from_cur, active_table)
    target_rate = _lookup_rate(to_cur, active_table)

    # Bridge through the shared base currency (USD) to support arbitrary pairs.
    usd_equivalent = amount / source_rate
    gross_converted = usd_equivalent * target_rate

    # Deduct the keyword-only partner fee percentage and round to cents/paise.
    net_converted = gross_converted * (1.0 - fee_pct / 100.0)
    return round(net_converted, 2)


def main() -> None:
    """Run demonstration conversions showcasing default, cross-currency, and fee calls."""
    scenarios: list[tuple[str, float]] = [
        ("100 USD -> INR (no fee)", convert(100)),
        ("100 USD -> INR (1.5% fee)", convert(100, fee_pct=1.5)),
        ("250 EUR -> INR (1.0% fee)", convert(250, "EUR", "INR", fee_pct=1.0)),
        ("500 GBP -> USD (0.5% fee)", convert(500, "GBP", "USD", fee_pct=0.5)),
    ]

    for label, converted_value in scenarios:
        print(f"{label}: {converted_value:.2f}")


if __name__ == "__main__":
    main()
