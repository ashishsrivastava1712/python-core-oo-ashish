"""Problem 10.4: Application Configuration Loader — Main Demo (Medium).

Problem:
    Demonstrate loading `Config` from a dict containing an unknown key,
    serializing it to JSON, and creating an updated copy via `replace()`.

Approach:
    1. Configure simple `WARNING` logging so unknown-key warnings print cleanly.
    2. Build `cfg = Config.from_dict(...)` with valid and unknown keys.
    3. Print `cfg`, `cfg.to_json()`, and `replace(cfg, debug=True).debug`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from dataclasses import replace
import logging
from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from config import Config


def main() -> None:
    """Run the application configuration loader demonstration."""
    # Format warnings cleanly as `WARNING: ignoring unknown config keys: ...`.
    logging.basicConfig(
        level=logging.WARNING,
        format="%(levelname)s: %(message)s",
        stream=sys.stdout,
    )

    raw_config = {
        "host": "0.0.0.0",
        "port": 9000,
        "tags": ["api", "prod"],
        "legacy_flag": True,
    }

    # Load known fields while logging a warning for 'legacy_flag'.
    cfg = Config.from_dict(raw_config)
    print(cfg)
    print(cfg.to_json())

    # Create a new copy with debug=True without mutating the original cfg.
    debug_cfg = replace(cfg, debug=True)
    print(debug_cfg.debug)


if __name__ == "__main__":
    main()
