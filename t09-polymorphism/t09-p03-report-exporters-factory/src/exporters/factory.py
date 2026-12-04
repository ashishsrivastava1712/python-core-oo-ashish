"""Problem 9.3: Report Exporters Using ABC and a Factory — Factory Function (Medium).

Problem:
    Return the right `Exporter` subclass for a requested file extension
    (`csv`, `json`, `html`) without leaking concrete classes to callers, and
    raise `UnsupportedFormatError` for unknown extensions.

Approach:
    1. Store a simple mapping from extension name to concrete exporter class.
    2. Normalize the incoming extension (strip whitespace/dots, lowercase).
    3. Instantiate and return the matching `Exporter`, or raise
       `UnsupportedFormatError` with the exact supported formats hint.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from exporters.base import Exporter, UnsupportedFormatError
from exporters.csv_exporter import CsvExporter
from exporters.html_exporter import HtmlExporter
from exporters.json_exporter import JsonExporter

# Map normalized file extensions to their concrete Exporter classes.
_EXPORTERS: dict[str, type[Exporter]] = {
    "csv": CsvExporter,
    "json": JsonExporter,
    "html": HtmlExporter,
}


def get_exporter(extension: str) -> Exporter:
    """Return a concrete `Exporter` instance for the given format extension.

    Args:
        extension: Format name such as `'csv'`, `'json'`, or `'html'`
            (leading dots and mixed case are handled gracefully).

    Returns:
        An instantiated `Exporter` matching the requested format.

    Raises:
        UnsupportedFormatError: If `extension` is not one of csv, json, html.
    """
    # Normalize input like '.CSV' or ' json ' -> 'csv' / 'json'.
    key = extension.strip().lstrip(".").lower()

    exporter_cls = _EXPORTERS.get(key)
    if exporter_cls is None:
        raise UnsupportedFormatError(
            f"'{extension}' is not supported. Use: csv, json, html"
        )

    return exporter_cls()
