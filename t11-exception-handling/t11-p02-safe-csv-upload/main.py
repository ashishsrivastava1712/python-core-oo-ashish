"""Problem 11.2: Safe CSV Upload Processing — Main Demo (Easy).

Problem:
    Demonstrate processing a temporary payment CSV containing both valid and
    invalid rows while guaranteeing lock-file cleanup in `finally`.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Write the sample CSV (`1,150`, `2,abc`, `3,250`) into a temporary folder.
    3. Call `process_payments(csv_path)` and print the exact summary dictionary.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations

from pathlib import Path
import sys
import tempfile

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from payments import process_payments


def main() -> None:
    """Create a temporary sample CSV, process it, and print the result."""
    sample_csv = "id,amount\n1,150\n2,abc\n3,250\n"

    # Use a temporary directory so no stray files are left behind.
    with tempfile.TemporaryDirectory() as tmp_dir:
        csv_path = Path(tmp_dir) / "payments.csv"
        csv_path.write_text(sample_csv, encoding="utf-8")

        result = process_payments(csv_path)
        print(result)


if __name__ == "__main__":
    main()
