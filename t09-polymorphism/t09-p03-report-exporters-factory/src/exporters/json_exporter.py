"""Problem 9.3: Report Exporters Using ABC and a Factory — JSON Exporter (Medium).

Problem:
    Export tabular row dictionaries into a standard JSON array string.

Approach:
    Use Python's built-in `json.dumps(rows)` to serialize the list of
    dictionaries into clean, standards-compliant JSON.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

import json
from typing import Any

from exporters.base import Exporter


class JsonExporter(Exporter):
    """Concrete exporter that formats report rows as a JSON array."""

    def export(self, rows: list[dict[str, Any]]) -> str:
        """Serialize `rows` into a JSON string.

        Args:
            rows: List of row dictionaries to serialize.

        Returns:
            JSON array string representation of `rows`.
        """
        # Standard json.dumps produces '[{"id": 1, "name": "Asha"}, ...]'.
        return json.dumps(rows)
