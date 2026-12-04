"""Problem 10.2: Patient Record with Safe Defaults — Main Demo (Easy).

Problem:
    Verify that mutating one patient's `allergies` list never leaks into
    another patient's record thanks to `field(default_factory=list)`.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Create two patients (`Asha` and `Ravi`) using the default `allergies`.
    3. Append `'penicillin'` to Asha's allergies and print Asha's full record
       plus Ravi's allergies (`[]`).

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

from patient import Patient


def main() -> None:
    """Demonstrate isolated default allergy lists across Patient instances."""
    # Both patients start with default empty allergy lists.
    asha = Patient(name="Asha", age=34)
    ravi = Patient(name="Ravi", age=40)

    # Mutating Asha's allergy list must NOT affect Ravi's list.
    asha.allergies.append("penicillin")

    print(asha)
    print(ravi.allergies)


if __name__ == "__main__":
    main()
