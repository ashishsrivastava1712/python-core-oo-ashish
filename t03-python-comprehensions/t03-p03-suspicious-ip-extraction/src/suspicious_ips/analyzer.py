"""Suspicious IP Extraction from Server Logs.

Parses structured HTTP access log entries, extracts the unique client IP
addresses responsible for HTTP 5xx server errors using a set comprehension,
and tabulates per-IP error counts using a dictionary comprehension.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypedDict


class ParsedLogEntry(TypedDict):
    """Structured fields extracted from a single access log line."""

    ip: str
    method: str
    endpoint: str
    status: int


def parse_access_line(raw_line: str) -> ParsedLogEntry | None:
    """Parse a space-delimited log entry of the form ``<ip> <method> <path> <status>``.

    Args:
        raw_line: Raw log text representing one HTTP request.

    Returns:
        A ``ParsedLogEntry`` dictionary when valid, or ``None`` if malformed.
    """
    tokens = raw_line.strip().split()
    if len(tokens) != 4:
        return None

    client_ip, http_method, endpoint_path, raw_status = tokens
    try:
        status_code = int(raw_status)
    except ValueError:
        return None

    return {
        "ip": client_ip,
        "method": http_method,
        "endpoint": endpoint_path,
        "status": status_code,
    }


def identify_error_sources(
    entries: Sequence[str],
    min_status: int = 500,
) -> tuple[list[str], dict[str, int]]:
    """Extract sorted unique IPs causing server errors and their error frequencies.

    Args:
        entries: Sequence of raw server log lines.
        min_status: Minimum HTTP status code considered a server error (default ``500``).

    Returns:
        A tuple ``(unique_ips, error_counts)`` where ``unique_ips`` is a sorted list
        of offending IP addresses and ``error_counts`` maps each IP to its error tally.
    """
    # Parse all well-formed lines and retain only server-error events
    parsed_records = [
        record
        for line in entries
        if (record := parse_access_line(line)) is not None
    ]
    failing_ips = [
        record["ip"]
        for record in parsed_records
        if record["status"] >= min_status
    ]

    # Use a set comprehension to deduplicate offending IP addresses
    unique_error_ips = {ip_addr for ip_addr in failing_ips}
    ordered_ips = sorted(unique_error_ips)

    # Use a dictionary comprehension to count 5xx responses per unique IP
    error_counts = {
        ip_addr: failing_ips.count(ip_addr)
        for ip_addr in ordered_ips
    }
    return ordered_ips, error_counts


def run_demo() -> None:
    """Demonstrate server-error IP extraction on representative access logs."""
    sample_logs = [
        "192.168.1.10 GET /health 200",
        "192.168.1.42 POST /checkout 500",
        "192.168.1.15 GET /catalog 200",
        "192.168.1.77 POST /billing 502",
        "192.168.1.42 GET /orders 503",
        "192.168.1.42 POST /checkout 504",
        "192.168.1.10 GET /profile 404",
    ]

    suspicious_ips, counts = identify_error_sources(sample_logs)
    print(f"Suspicious IPs (HTTP 5xx): {suspicious_ips}")
    print(f"Error counts per IP      : {counts}")


if __name__ == "__main__":
    run_demo()
