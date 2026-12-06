"""Problem 11.3: Consistent API Error Responses — Main Demo (Medium).

Problem:
    Demonstrate translating `UserNotFound`, chained `ServiceUnavailable`, and
    unexpected exceptions into consistent, leak-free API error responses.

Approach:
    1. Add the local `src/` directory to `sys.path` for direct execution.
    2. Convert `UserNotFound(42)`, a `ServiceUnavailable('Billing')` chained
       from `TimeoutError`, and an unexpected `RuntimeError` via `to_response`.
    3. Print the resulting `(status_code, body)` tuples.

Author: Ashish Srivastava
Date: 06/12/2026
"""

from __future__ import annotations

import logging
from pathlib import Path
import sys

# Ensure the local `src/` folder is searched first when running `python main.py`.
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from api_errors import ServiceUnavailable, UserNotFound, to_response


def main() -> None:
    """Demonstrate API error response mapping across known and unknown errors."""
    # Silence internal server logs in stdout output; attach NullHandler cleanly.
    logging.getLogger("api_errors").addHandler(logging.NullHandler())

    # 1. Known 404 domain error.
    print(to_response(UserNotFound(42)))

    # 2. Chained 503 error using `raise ... from ...` (internal cause not leaked).
    try:
        try:
            raise TimeoutError("billing socket timed out")
        except TimeoutError as cause:
            raise ServiceUnavailable("Billing") from cause
    except ServiceUnavailable as err:
        print(to_response(err))

    # 3. Unexpected exception mapped safely to a generic 500 response.
    print(to_response(RuntimeError("sensitive db details")))


if __name__ == "__main__":
    main()
