"""Problem 11.2: Safe CSV Upload Processing — Payment Batch Processor (Easy).

Problem:
    A payment batch job reads an uploaded CSV file (`id,amount`), sums valid
    amounts, records row-level errors without aborting the entire batch, and
    always cleans up its `.lock` file even if an unexpected failure occurs.

Approach:
    1. Define `InvalidAmountError(ValueError)` for malformed or non-positive
       amount cells.
    2. Create a temporary `.lock` file before processing and wrap file
       processing in `try / finally` so `lock_path.unlink(missing_ok=True)`
       ALWAYS runs on exit.
    3. Use `with open(...)` and `csv.DictReader` to close the file handle
       deterministically while enumerating from line 2 (after the header).
    4. Catch `InvalidAmountError` per row and collect `(line_no, message)`
       tuples in the returned summary dictionary.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any


class InvalidAmountError(ValueError):
    """Raised when a CSV row contains a missing, non-numeric, or invalid amount."""


def parse_amount(raw_amount: str | None) -> int:
    """Parse a raw CSV amount string into a positive integer.

    Args:
        raw_amount: Raw text from the `'amount'` column.

    Returns:
        Parsed positive integer amount.

    Raises:
        InvalidAmountError: If `raw_amount` cannot be parsed or is not positive.
    """
    text = "" if raw_amount is None else raw_amount.strip()
    try:
        value = int(text)
    except ValueError as err:
        raise InvalidAmountError(f"invalid amount: {text}") from err

    if value <= 0:
        raise InvalidAmountError(f"invalid amount: {text}")
    return value


def process_payments(csv_path: str | Path) -> dict[str, Any]:
    """Process a payments CSV safely with guaranteed lock-file cleanup.

    Args:
        csv_path: Path to a CSV file containing `id,amount` columns.

    Returns:
        Summary dictionary with keys:
            - `'processed'`: count of valid payment rows
            - `'failed'`: list of `(line_number, error_message)` tuples
            - `'total'`: integer sum of all valid amounts
    """
    path = Path(csv_path)
    lock_path = path.with_suffix(f"{path.suffix}.lock")

    processed = 0
    total = 0
    failed: list[tuple[int, str]] = []

    # Acquire the batch lock before reading the CSV file.
    lock_path.touch()
    try:
        # Context manager guarantees the file handle closes automatically.
        with path.open(mode="r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)

            # Line 1 is the CSV header, so data rows start at line 2.
            for line_number, row in enumerate(reader, start=2):
                try:
                    amount = parse_amount(row.get("amount"))
                except InvalidAmountError as err:
                    # Record the bad row and keep processing the rest of the batch.
                    failed.append((line_number, str(err)))
                else:
                    processed += 1
                    total += amount
    finally:
        # Always remove the lock file whether processing succeeded or raised.
        lock_path.unlink(missing_ok=True)

    return {"processed": processed, "failed": failed, "total": total}
