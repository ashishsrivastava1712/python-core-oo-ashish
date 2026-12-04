"""Problem 9.3: Report Exporters Using ABC and a Factory — HTML Exporter (Medium).

Problem:
    Export tabular row dictionaries into a clean HTML `<table>` string with
    header cells (`<th>`) and body cells (`<td>`).

Approach:
    1. Return an empty `<table></table>` if `rows` is empty.
    2. Build `<thead>` from the keys of the first row and `<tbody>` rows for
       every dictionary, escaping special HTML characters with `html.escape`.
    3. Join the table rows cleanly inside `<table>...</table>`.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

import html
from typing import Any

from exporters.base import Exporter


class HtmlExporter(Exporter):
    """Concrete exporter that formats report rows as an HTML table."""

    def export(self, rows: list[dict[str, Any]]) -> str:
        """Serialize `rows` into an HTML `<table>` element.

        Args:
            rows: List of row dictionaries to render as table rows.

        Returns:
            Clean HTML `<table>...</table>` string.
        """
        if not rows:
            return "<table></table>"

        # Extract column headers from the first record.
        headers = list(rows[0].keys())

        # Build the header row with escaped column names.
        header_cells = "".join(
            f"<th>{html.escape(str(col))}</th>" for col in headers
        )
        table_lines = ["<table>", f"  <thead><tr>{header_cells}</tr></thead>", "  <tbody>"]

        # Build one <tr> per data dictionary.
        for row in rows:
            cells = "".join(
                f"<td>{html.escape(str(row.get(col, '')))}</td>"
                for col in headers
            )
            table_lines.append(f"    <tr>{cells}</tr>")

        table_lines.extend(["  </tbody>", "</table>"])
        return "\n".join(table_lines)
