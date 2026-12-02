# T03-P03: Suspicious IP Extraction from Server Logs

**Difficulty:** Intermediate

## Problem Overview

A security analyst needs to scan raw HTTP server access logs, isolate every client IP address associated with server-side errors (HTTP status 500 and above), and summarize how many errors each IP triggered.

## Approach

1. Parse each whitespace-separated log line into a typed `ParsedLogEntry` dictionary while safely ignoring malformed lines.
2. Collect IPs from requests where `status >= 500`.
3. Deduplicate offending addresses with a set comprehension and sort them deterministically.
4. Build the frequency table using a dictionary comprehension keyed by each unique IP address.

## Sample Input

```python
[
    "192.168.1.10 GET /health 200",
    "192.168.1.42 POST /checkout 500",
    "192.168.1.15 GET /catalog 200",
    "192.168.1.77 POST /billing 502",
    "192.168.1.42 GET /orders 503",
    "192.168.1.42 POST /checkout 504",
    "192.168.1.10 GET /profile 404",
]
```

## Sample Output

```python
suspicious_ips = ["192.168.1.42", "192.168.1.77"]
counts = {"192.168.1.42": 3, "192.168.1.77": 1}
```

## Running the Module

```powershell
$env:PYTHONPATH = "src"
python -m suspicious_ips.analyzer
```

Or run directly:

```powershell
python src/suspicious_ips/analyzer.py
```
