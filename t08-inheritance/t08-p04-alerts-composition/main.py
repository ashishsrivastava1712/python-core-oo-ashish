"""Problem 8.4: Escaping Class Explosion — Runner (Medium).

Problem:
    Run the workbook sample scenario demonstrating composed ``Alert`` objects
    sending an urgent SMS alert and a normal email alert.

Approach:
    1. Add the local ``src`` directory to ``sys.path`` if needed.
    2. Print ``Alert(SmsChannel(), Urgent()).send("Disk full")`` and
       ``Alert(EmailChannel(), Normal()).send("Weekly report")``.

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

from alerts import Alert, EmailChannel, Normal, SmsChannel, Urgent


def main() -> None:
    """Send sample alerts using channel + priority composition."""
    urgent_sms = Alert(SmsChannel(), Urgent())
    normal_email = Alert(EmailChannel(), Normal())

    print(urgent_sms.send("Disk full"))
    print(normal_email.send("Weekly report"))


if __name__ == "__main__":
    main()
