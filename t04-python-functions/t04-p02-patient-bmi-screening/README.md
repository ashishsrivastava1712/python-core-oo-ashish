# 4.2 - Patient BMI Screening

**Difficulty:** Easy

## Industry Scenario
An outpatient clinic check-in system calculates a patient's Body Mass Index (BMI) from height and weight measurements and attaches a clinical category tag before the consultation begins.

## Problem Statement
Implement:

```python
bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]
```

Formula:

```text
BMI = weight_kg / (height_m ** 2)
```

Classification thresholds:
- Below `18.5`: `Underweight`
- `18.5` to below `25.0`: `Normal`
- `25.0` to below `30.0`: `Overweight`
- `30.0` or above: `Obese`

Raise `ValueError` when either `weight_kg` or `height_m` is zero, negative, or non-finite.

## Design Approach
- Input guards are isolated in `_validate_positive_measurement`, rejecting non-positive, `NaN`, and infinite measurements early.
- `_BMI_BANDS` stores ordered upper boundaries so `_classify_bmi` resolves categories cleanly without repeated nested branches.
- The returned tuple pairs the two-decimal rounded score with the category string.

## Usage

Run the demonstration script:

```powershell
uv run --active python src/bmi_screening/bmi.py
```

Or import in Python:

```python
from bmi_screening import bmi_and_category

print(bmi_and_category(70, 1.75))  # (22.86, 'Normal')
print(bmi_and_category(95, 1.70))  # (32.87, 'Obese')
```

## Sample Output

```text
Patient A (50.0 kg, 1.72 m) -> (16.9, 'Underweight')
Patient B (70.0 kg, 1.75 m) -> (22.86, 'Normal')
Patient C (82.0 kg, 1.74 m) -> (27.08, 'Overweight')
Patient D (95.0 kg, 1.7 m) -> (32.87, 'Obese')
```
