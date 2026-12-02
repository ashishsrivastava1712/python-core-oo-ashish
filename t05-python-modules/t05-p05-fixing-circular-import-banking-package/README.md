# T05-P05: Fixing a Circular Import in a Banking Package

## Overview
Illustrates why mutual top-level imports between `bank.accounts` and `bank.transactions` fail at runtime, and compares two clean architectural resolutions side by side.

## Package Layouts
- `src/broken/bank/`: Reproduces the circular import failure where `accounts.py` and `transactions.py` eagerly import each other at module load time.
- `src/solution_a/bank/`: **Shared Types Module (Preferred)**. Moves the core `Account` model into `bank/types.py`, establishing a clear one-way dependency graph (`accounts -> types`, `transactions -> types`).
- `src/solution_b/bank/`: **Type-Checking Guards**. Uses `from __future__ import annotations` with `if TYPE_CHECKING:` so cross-module imports are evaluated only by static type checkers and skipped at runtime.

## Why Solution A Is Preferred
Extracting shared domain models into a dedicated module keeps dependency direction explicit and scales smoothly even when modules need runtime access to shared classes. Solution B is best reserved for cases where an import exists solely for type annotations.

## Running Each Variant
From the problem directory:

```powershell
# Solution A (Shared types module)
$env:PYTHONPATH = "src/solution_a"
python -m bank.transactions

# Solution B (TYPE_CHECKING guard)
$env:PYTHONPATH = "src/solution_b"
python -m bank.transactions

# Broken baseline (raises ImportError due to circular import)
$env:PYTHONPATH = "src/broken"
python -c "import bank.accounts"
```
