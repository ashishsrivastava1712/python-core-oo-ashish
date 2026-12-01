"""Suspicious IP Extraction (Topic 3.3 - Intermediate).

Problem:
    Parse server log lines formatted as ``'IP METHOD PATH STATUS'``, extract
    the unique client IPs that triggered HTTP 5xx server errors
    (``status >= 500``) using a set comprehension, and build a dictionary of
    error counts per IP using a dict comprehension.

Approach:
    1. Split each log line into ``(ip, method, path, status)`` and collect
       all IPs whose integer status code is ``>= 500``.
    2. Use a set comprehension to deduplicate the offending IPs, then sort
       them for deterministic output.
    3. Use a dict comprehension to count how many 5xx errors each unique IP
       produced.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations


def extract_suspicious_ips(
    logs: list[str],
    min_status: int = 500,
) -> tuple[list[str], dict[str, int]]:
    """Extract sorted unique error IPs and per-IP 5xx error counts.

    Args:
        logs: List of space-separated log lines (``'IP METHOD PATH STATUS'``).
        min_status: Minimum HTTP status code treated as an error (default 500).

    Returns:
        A tuple ``(ips, counts)`` where ``ips`` is a sorted list of unique
        error IP addresses and ``counts`` maps each IP to its error count.
    """
    # Collect the IP from every well-formed log line whose status >= min_status.
    error_ips = [
        parts[0]
        for line in logs
        if len(parts := line.split()) == 4 and int(parts[3]) >= min_status
    ]

    # Set comprehension removes duplicate IPs; sorting gives deterministic order.
    unique_ips = {ip for ip in error_ips}
    ips = sorted(unique_ips)

    # Dict comprehension maps each unique error IP to its frequency.
    counts = {ip: error_ips.count(ip) for ip in ips}

    return ips, counts


if __name__ == "__main__":
    sample_logs = [
        "10.0.0.1 GET /home 200",
        "10.0.0.2 POST /pay 500",
        "10.0.0.3 GET /orders 502",
        "10.0.0.2 POST /pay 503",
        "10.0.0.1 GET /about 404",
    ]
    ips, counts = extract_suspicious_ips(sample_logs)
    print(f"ips = {ips}")
    print(f"counts = {counts}")
