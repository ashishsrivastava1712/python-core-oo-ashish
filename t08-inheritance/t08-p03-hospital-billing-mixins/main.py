"""Problem 8.3: Audit, Timestamp and Soft-Delete Mixins — Runner (Medium).

Problem:
    Run the workbook sample demonstrating ``Invoice.__mro__`` and the exact
    cooperative ``super().save()`` execution trace.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed.
    2. Print the MRO class names of ``Invoice`` and the event list returned
       by ``Invoice("INV-101", 5000).save()``.

Author: Ashish Srivastava
Date: 04/12/2026
"""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure local 'src' folder is importable when running `python main.py` directly.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from billing import Invoice


def main() -> None:
    """Display Invoice MRO order and the cooperative save() trace."""
    # Print the Method Resolution Order class names.
    print([cls.__name__ for cls in Invoice.__mro__])

    # Create an invoice and run save() through every mixin down to Base.
    inv = Invoice("INV-101", 5000)
    print(inv.save())


if __name__ == "__main__":
    main()
