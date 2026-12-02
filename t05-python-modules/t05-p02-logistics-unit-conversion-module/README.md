# T05-P02: Logistics Unit Conversion Module

## Overview
A reusable Python module for freight and warehouse teams that standardizes distance (`km` to `miles`) and weight (`kg` to `lb`) conversions with shared module-level constants and a clean CLI entry point.

## Key Components
- `MILES_PER_KILOMETER` and `POUNDS_PER_KILOGRAM` module constants.
- `km_to_miles(kilometers)`: Converts non-negative distances from kilometers to miles.
- `kg_to_lb(kilograms)`: Converts non-negative weights from kilograms to pounds.
- `convert_measurement(value, unit)`: Dispatches a conversion by unit code.
- `if __name__ == "__main__"` guard so importing the module triggers no CLI side effects.

## Usage
From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python -m logistics.units 5 km
# 3.11 miles

python -m logistics.units 5 kg
# 11.02 lb
```

Running without arguments displays a sample conversion table:

```powershell
python -m logistics.units
```
