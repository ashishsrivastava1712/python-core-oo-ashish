# P01 - Savings Account Basics

## Problem Overview

Build a foundational `Account` class that tracks an account holder's name and balance, supports deposits and withdrawals, and enforces basic financial safety rules against invalid transaction values and overdrafts.

## Package Layout

```text
t07-p01-savings-account-basics/
├── main.py
├── pyproject.toml
├── requirements.txt
├── README.md
└── src/
    └── account/
        ├── __init__.py
        └── account.py
```

## Design and Behavior

- `Account(owner, opening_balance=0.0)` validates that the owner name is non-empty and the opening balance is not negative.
- `deposit(amount)` verifies that the amount is strictly positive before adding it to `balance`.
- `withdraw(amount)` verifies that the amount is strictly positive and does not exceed `balance`; otherwise raises `ValueError`.
- `main.py` provides an interactive command-line workflow that runs a deposit and withdrawal sequence and reports any validation errors.

## Usage

Run the interactive program from the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

Run the standalone demonstration inside the module:

```powershell
$env:PYTHONPATH = "src"
python -m account.account
```

## Sample Run

```text
Enter account owner: Neha Verma
Enter opening balance: 2500
Enter deposit amount: 750
Balance after deposit: 3250.00
Enter withdrawal amount: 400
Current balance: 2850.00
```

When attempting to withdraw beyond the available balance:

```text
Enter withdrawal amount: 6000
Transaction error: Insufficient balance for withdrawal.
```
