# P03 - Audit, Timestamp, and Soft-Delete Mixins for Hospital Billing

## Overview

This package illustrates cooperative multiple inheritance in Python using small, single-purpose mixins. A hospital `Invoice` combines auditing, UTC timestamping, soft-delete validation, and base persistence into a deterministic `save()` pipeline governed by Python's Method Resolution Order (MRO).

## Package Layout

```text
t08-p03-hospital-billing-mixins/
|-- src/
|   `-- billing/
|       |-- __init__.py
|       |-- base.py
|       |-- invoice.py
|       `-- mixins.py
|-- main.py
|-- pyproject.toml
|-- requirements.txt
`-- README.md
```

## Cooperative Mixin Chain

- `Base`: Owns the shared `log` list and appends `"base:persisted"` at the end of `save()`.
- `AuditMixin(Base)`: Appends `"audit:begin"` and delegates via `super().save()`.
- `TimestampMixin(Base)`: Stamps `updated_at` in UTC, appends `"timestamp:set"`, and delegates via `super().save()`.
- `SoftDeleteMixin(Base)`: Verifies the invoice is not marked deleted, appends `"softdelete:check"`, and delegates via `super().save()`.
- `Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base)`: Composes all three mixins above `Base` and validates a positive `invoice_id`.

## Sample Output

```text
Invoice #1042 MRO: ['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']
Execution log: ['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
```

## Running the Program

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py --demo
```
