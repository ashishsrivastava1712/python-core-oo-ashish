# T03-P03: Suspicious IP Extraction from Server Logs

**Difficulty:** Intermediate

## Problem Overview

A security analyst needs to scan raw HTTP server access logs, isolate every client IP address associated with server-side errors (HTTP status 500 and above), and summarize how many errors each IP triggered.

## Class-Based Usage

Create a `SuspiciousIPAnalyzer` and call `analyze` with the log lines. The minimum status code is configurable and defaults to `500`.

```python
from suspicious_ips import SuspiciousIPAnalyzer

logs = [
    "192.168.1.10 GET /health 200",
    "192.168.1.42 POST /checkout 500",
    "192.168.1.77 POST /billing 502",
    "192.168.1.42 GET /orders 503",
]

analyzer = SuspiciousIPAnalyzer()
suspicious_ips, counts = analyzer.analyze(logs)
print(suspicious_ips)  # ["192.168.1.42", "192.168.1.77"]
print(counts)          # {"192.168.1.42": 2, "192.168.1.77": 1}
```

Malformed log lines and non-integer status codes are ignored. The original `extract_suspicious_ips(logs, min_status=500)` function remains available for compatibility.

## Approach

1. Parse whitespace-separated log lines and skip malformed entries.
2. Collect IPs from requests whose status meets the configured threshold.
3. Deduplicate offending addresses with a set comprehension and sort them deterministically.
4. Build the frequency table with a dictionary comprehension.

## Running the Module

```powershell
$env:PYTHONPATH = "src"
python -m suspicious_ips.analyzer
```

Or run directly:

```powershell
python src/suspicious_ips/analyzer.py
```
