# T11-P03: Consistent API Error Responses

## Problem Statement

Design a clean exception hierarchy and boundary translator for an HTTP API so
every failure returns a predictable JSON-compatible error envelope without
leaking internal stack details, connection strings, or credentials to clients.

## Approach

- Define a base `DomainAPIError` carrying an HTTP `status_code`, a stable
  `error_code`, and a client-safe `public_message`.
- Specialize domain errors into `AccountNotFoundError` (404),
  `UpstreamServiceError` (503), and `PayloadValidationError` (400).
- Wrap low-level infrastructure exceptions using `raise ... from exc` so the
  original cause is preserved on `exc.__cause__` for server-side logging.
- Convert any unrecognized `Exception` into a generic HTTP 500 response via
  `build_error_response()`.

## Project Layout

```text
t11-p03-consistent-api-error-responses/
├── src/
│   └── api_errors/
│       ├── __init__.py
│       ├── exceptions.py
│       └── handler.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Usage

```powershell
$env:PYTHONPATH = "src"
python main.py
```

### Sample Output

```text
GET /accounts/4021     -> HTTP 404 | {'error': {'code': 'ACCOUNT_NOT_FOUND', 'message': 'Account 4021 was not found.'}}
GET /billing/ledger    -> HTTP 503 | {'error': {'code': 'UPSTREAM_UNAVAILABLE', 'message': "Service 'billing-ledger' is temporarily unavailable."}}
POST /invoices         -> HTTP 400 | {'error': {'code': 'INVALID_PAYLOAD', 'message': "Invalid field 'currency': must be a 3-letter ISO code."}}
GET /pricing/quote     -> HTTP 500 | {'error': {'code': 'INTERNAL_ERROR', 'message': 'An unexpected internal error occurred.'}}
```
