"""Suspicious IP Extraction (Topic 3.3 - Intermediate).

Parse server log lines formatted as ``'IP METHOD PATH STATUS'`` and report
unique client IPs that triggered HTTP server errors.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations


class SuspiciousIPAnalyzer:
    """Analyze server logs for IP addresses that trigger HTTP errors."""

    def __init__(self, min_status: int = 500) -> None:
        """Create an analyzer with the minimum status treated as an error."""
        self.min_status = min_status

    def analyze(self, logs: list[str]) -> tuple[list[str], dict[str, int]]:
        """Return sorted unique error IPs and their per-IP error counts.

        Malformed lines and lines with non-integer status codes are ignored.
        """
        error_ips: list[str] = []

        for line in logs:
            parts = line.split()
            if len(parts) != 4:
                continue

            try:
                status = int(parts[3])
            except ValueError:
                continue

            if status >= self.min_status:
                error_ips.append(parts[0])

        unique_ips = {ip for ip in error_ips}
        ips = sorted(unique_ips)
        counts = {ip: error_ips.count(ip) for ip in ips}
        return ips, counts


def extract_suspicious_ips(
    logs: list[str],
    min_status: int = 500,
) -> tuple[list[str], dict[str, int]]:
    """Compatibility wrapper for callers of the original function API."""
    return SuspiciousIPAnalyzer(min_status).analyze(logs)


if __name__ == "__main__":
    sample_logs = [
        "10.0.0.1 GET /home 200",
        "10.0.0.2 POST /pay 500",
        "10.0.0.3 GET /orders 502",
        "10.0.0.2 POST /pay 503",
        "10.0.0.1 GET /about 404",
    ]
    ips, counts = SuspiciousIPAnalyzer().analyze(sample_logs)
    print(f"ips = {ips}")
    print(f"counts = {counts}")
