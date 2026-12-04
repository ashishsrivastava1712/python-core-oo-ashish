"""Problem 9.3: Report Exporters Using ABC and a Factory — Main Demo (Medium).

Problem:
    Demonstrate exporting sample report rows into CSV, JSON, and HTML via
    the factory function, handling an unsupported format, and verifying that
    the abstract base class `Exporter` cannot be instantiated directly.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Export `[{'id': 1, 'name': 'Asha'}, {'id': 2, 'name': 'Ravi'}]` using
       `get_exporter('csv')`, `get_exporter('json')`, and `get_exporter('html')`.
    3. Demonstrate `UnsupportedFormatError` on `'xml'` and `TypeError` when
       trying to instantiate `Exporter()` directly.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from exporters import Exporter, UnsupportedFormatError, get_exporter


def main() -> None:
    """Run the report exporter factory demonstration."""
    rows = [
        {"id": 1, "name": "Asha"},
        {"id": 2, "name": "Ravi"},
    ]

    # Export to CSV, JSON, and HTML through the common Exporter interface.
    print("--- CSV ---")
    print(get_exporter("csv").export(rows))

    print("\n--- JSON ---")
    print(get_exporter("json").export(rows))

    print("\n--- HTML ---")
    print(get_exporter("html").export(rows))

    # Demonstrate UnsupportedFormatError for an unknown extension.
    print("\n--- Unsupported Format ---")
    try:
        get_exporter("xml")
    except UnsupportedFormatError as err:
        print(f"UnsupportedFormatError: {err}")

    # Verify ABC prevents direct instantiation of Exporter.
    print("\n--- Abstract Base Class Check ---")
    try:
        Exporter()  # type: ignore[abstract]
    except TypeError as err:
        print(f"TypeError: {err}")


if __name__ == "__main__":
    main()
