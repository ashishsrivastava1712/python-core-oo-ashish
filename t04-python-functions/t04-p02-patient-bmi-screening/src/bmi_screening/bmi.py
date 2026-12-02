"""Patient BMI Screening.

Computes a patient's Body Mass Index (BMI) from metric measurements (kilograms
and meters), validates input measurements against non-positive or non-finite
values, and returns both the rounded numeric score and its clinical category.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

import math

# Ordered upper bounds (exclusive) paired with standard WHO BMI labels.
_BMI_BANDS: tuple[tuple[float, str], ...] = (
    (18.5, "Underweight"),
    (25.0, "Normal"),
    (30.0, "Overweight"),
)


def _validate_positive_measurement(value: float, label: str) -> None:
    """Ensure a physical measurement is finite and strictly greater than zero."""
    if not math.isfinite(value) or value <= 0.0:
        raise ValueError(f"{label} must be a positive finite number, got {value}.")


def _classify_bmi(raw_bmi: float) -> str:
    """Map an unrounded BMI value to its clinical category label."""
    for upper_limit, category in _BMI_BANDS:
        if raw_bmi < upper_limit:
            return category
    return "Obese"


def bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]:
    """Calculate BMI rounded to 2 decimals alongside its health classification.

    Args:
        weight_kg: Patient weight in kilograms (must be strictly positive).
        height_m: Patient height in meters (must be strictly positive).

    Returns:
        A ``(bmi_value, category)`` tuple where ``bmi_value`` is rounded to
        two decimal places and ``category`` is one of ``"Underweight"``,
        ``"Normal"``, ``"Overweight"``, or ``"Obese"``.

    Raises:
        ValueError: If either ``weight_kg`` or ``height_m`` is non-positive or
            not a finite number.
    """
    _validate_positive_measurement(weight_kg, "weight_kg")
    _validate_positive_measurement(height_m, "height_m")

    # Apply the standard metric formula: weight (kg) / height^2 (m^2).
    raw_bmi = weight_kg / (height_m * height_m)
    label = _classify_bmi(raw_bmi)

    return round(raw_bmi, 2), label


def main() -> None:
    """Demonstrate BMI screening across representative clinic check-in cases."""
    check_ins: list[tuple[str, float, float]] = [
        ("Patient A", 50.0, 1.72),
        ("Patient B", 70.0, 1.75),
        ("Patient C", 82.0, 1.74),
        ("Patient D", 95.0, 1.70),
    ]

    for patient_name, mass_kg, stature_m in check_ins:
        score, tag = bmi_and_category(mass_kg, stature_m)
        print(f"{patient_name} ({mass_kg} kg, {stature_m} m) -> {(score, tag)}")


if __name__ == "__main__":
    main()
