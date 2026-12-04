"""Problem 9.3: Report Exporters Using ABC and a Factory — CSV Exporter (Medium).

Problem:
    Export tabular row dictionaries into clean, Unix-newline CSV text with
    a header row derived from the dictionary keys.

Approach:
    1. Return an empty string if `rows` is empty.
    2. Use `csv.DictWriter` with `io.StringIO` and `lineterminator='\\n'`
       so output never contains trailing `\\r` characters.
    3. Write the header row and all data rows, then strip the final trailing
       newline for clean output (`id,name\\n1,Asha\\n2,Ravi`).

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

import csv
import io
from typing import Any

from exporters.base import Exporter


class CsvExporter(Exporter):
    """Concrete exporter that formats report rows as CSV text."""

    def export(self, rows: list[dict[str, Any]]) -> str:
        """Serialize `rows` into clean CSV format with a header row.

        Args:
            rows: List of row dictionaries to serialize.

        Returns:
            CSV-formatted string using `\\n` line endings, or `""` if empty.
        """
        if not rows:
            return ""

        # Use the keys from the first row as CSV column headers.
        fieldnames = list(rows[0].keys())

        # Write to an in-memory buffer with clean '\n' line endings.
        buffer = io.StringIO()
        writer = csv.DictWriter(
            buffer,
            fieldnames=fieldnames,
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)

        # Remove trailing newline and any stray '\r' characters.
        return buffer.getvalue().replace("\r", "").rstrip("\n")
