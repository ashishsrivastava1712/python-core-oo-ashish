# T11-P01: ATM Withdrawal Flow

## Problem Statement

Simulate an ATM cash withdrawal operation that safely processes raw user text
input without crashing on invalid entries or overdrawing the customer's account.

## Approach

- Parse raw input inside a focused `try` block and handle `ValueError`
  explicitly rather than using a broad `except` clause.
- Place business-rule checks (positive amount validation and sufficient funds
  verification) inside the `else` branch so they run only when numeric parsing
  succeeds.
- Return an immutable `WithdrawalOutcome` dataclass containing approval status,
  dispensed amount, updated balance, and a clear user-facing message.

## Project Layout

```text
t11-p01-atm-withdrawal-flow/
├── src/
│   └── atm/
│       ├── __init__.py
│       └── withdrawal.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Usage

Run the demonstration script with `src` on `PYTHONPATH`:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

### Example Scenarios

| Starting Balance | Input | Status | Message |
| ---: | :--- | :--- | :--- |
| 3500 | `800` | APPROVED | Dispensed 800. Remaining balance: 2700. |
| 2700 | `abc` | DECLINED | Invalid withdrawal amount 'abc': enter a whole number. |
| 2700 | `-250` | DECLINED | Withdrawal amount must be greater than zero. |
| 2700 | `5000` | DECLINED | Insufficient balance for 5000. Available balance: 2700. |
