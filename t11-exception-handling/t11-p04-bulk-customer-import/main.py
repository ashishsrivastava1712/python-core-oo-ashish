"""Problem 11.4: Bulk Customer Import with ExceptionGroup — Main Demo (Medium).

Problem:
    Demonstrate validating a batch of customer records where one succeeds and
    three fail with different exception types (`ValueError` and `KeyError`),
    caught via Python 3.11+ `except*`.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Run `process_import` on 4 sample records (valid, negative age, missing
       age, and non-integer age).
    3. Print the imported IDs and grouped error lists matching the workbook.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations

from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from customer_import import process_import


def main() -> None:
    """Run the bulk customer import ExceptionGroup demonstration."""
    sample_records = [
        {"id": 1, "name": "Asha", "age": 29},
        {"id": 2, "name": "Ravi", "age": -5},
        {"id": 3, "name": "Meera"},
        {"id": 4, "name": "Kabir", "age": "twenty"},
    ]

    imported_ids, value_errors, key_errors = process_import(sample_records)

    print(f"imported ids: {imported_ids}")
    print(f"ValueError group: {value_errors}")
    print(f"KeyError group: {key_errors}")


if __name__ == "__main__":
    main()
