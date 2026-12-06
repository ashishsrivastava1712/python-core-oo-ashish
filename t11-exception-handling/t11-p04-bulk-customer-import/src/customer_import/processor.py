"""Problem 11.4: Bulk Customer Import with ExceptionGroup — Processor (Medium).

Problem:
    A bulk customer import job validates every incoming customer dictionary in
    one pass so valid customers are imported while ALL validation failures are
    collected together in a Python 3.11+ `ExceptionGroup` and handled by type
    using `except*`.

Approach:
    1. Define `validate_customer(record)` to check that `'age'` exists
       (`KeyError`), is an `int` (`ValueError`), and is `>= 0` (`ValueError`).
    2. Define `validate_batch(records, imported_ids)` to process every record,
       record valid customer IDs, collect all exceptions, and raise an
       `ExceptionGroup` if any record failed.
    3. Define `process_import(records)` using Python 3.11+ `except* ValueError`
       and `except* KeyError` to separate errors cleanly by exception type.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations

from typing import Any


def validate_customer(record: dict[str, Any]) -> int:
    """Validate a single customer record and return its customer ID.

    Args:
        record: Dictionary containing `'id'` and `'age'`.

    Returns:
        The customer's integer `'id'` when valid.

    Raises:
        KeyError: If the `'age'` field is missing.
        ValueError: If `'age'` is not an integer or is negative.
    """
    customer_id = record["id"]

    # Check required 'age' key first.
    if "age" not in record:
        raise KeyError(f"id {customer_id}: missing age")

    age = record["age"]

    # Guard against booleans (bool is a subclass of int) and non-integers.
    if isinstance(age, bool) or not isinstance(age, int):
        raise ValueError(f"id {customer_id}: age must be int")

    # Age must be zero or positive.
    if age < 0:
        raise ValueError(f"id {customer_id}: age must be >= 0")

    return int(customer_id)


def validate_batch(
    records: list[dict[str, Any]],
    imported_ids: list[int] | None = None,
) -> list[int]:
    """Validate all customer records and raise an `ExceptionGroup` on errors.

    Args:
        records: List of raw customer dictionaries to validate.
        imported_ids: Optional list populated in place with valid customer IDs
            so callers keep valid IDs even when an `ExceptionGroup` is raised.

    Returns:
        List of valid imported customer IDs (when no errors occur).

    Raises:
        ExceptionGroup: Containing all `ValueError` and `KeyError` failures
            found across the batch.
    """
    valid_ids = imported_ids if imported_ids is not None else []
    errors: list[Exception] = []

    for record in records:
        try:
            valid_ids.append(validate_customer(record))
        except (ValueError, KeyError) as err:
            # Collect every failure instead of stopping at the first bad record.
            errors.append(err)

    if errors:
        raise ExceptionGroup("Bulk customer import failed", errors)

    return valid_ids


def process_import(
    records: list[dict[str, Any]],
) -> tuple[list[int], list[str], list[str]]:
    """Run a bulk import and separate `ValueError` and `KeyError` via `except*`.

    Args:
        records: List of customer dictionaries to import.

    Returns:
        Tuple `(imported_ids, value_errors, key_errors)` containing valid IDs
        and grouped error messages.
    """
    imported_ids: list[int] = []
    value_errors: list[str] = []
    key_errors: list[str] = []

    try:
        validate_batch(records, imported_ids)
    except* ValueError as eg:
        # Handle every ValueError leaf inside the ExceptionGroup.
        value_errors.extend(str(err.args[0]) for err in eg.exceptions)
    except* KeyError as eg:
        # Use err.args[0] so KeyError messages do not get extra outer quotes.
        key_errors.extend(str(err.args[0]) for err in eg.exceptions)

    return imported_ids, value_errors, key_errors
