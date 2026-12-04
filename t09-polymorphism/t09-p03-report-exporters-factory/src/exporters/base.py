"""Problem 9.3: Report Exporters Using ABC and a Factory — Base Contract (Medium).

Problem:
    A reporting service exports tabular records into multiple formats (CSV,
    JSON, HTML). Every exporter must enforce a single `export(rows)` contract
    via Python's Abstract Base Class (`ABC`), and unsupported format requests
    must raise a dedicated domain exception.

Approach:
    1. Define `UnsupportedFormatError(ValueError)` for unknown format requests.
    2. Define `Exporter(ABC)` with an `@abstractmethod` `export(rows) -> str`.
    3. Because `Exporter` has an abstract method, Python prevents direct
       instantiation (`Exporter()` raises `TypeError`).

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class UnsupportedFormatError(ValueError):
    """Raised when a caller requests an unsupported report export format."""


class Exporter(ABC):
    """Abstract base class defining the contract for all report exporters."""

    @abstractmethod
    def export(self, rows: list[dict[str, Any]]) -> str:
        """Convert a list of row dictionaries into a formatted string.

        Args:
            rows: List of dictionaries where each dictionary represents a row.

        Returns:
            Serialized report content as a string.
        """
