"""Patient BMI Screening (Topic 4.2 - Easy).

Problem:
    Write a function ``bmi_and_category(weight_kg, height_m)`` that validates
    positive metric inputs, computes Body Mass Index (``weight / height**2``)
    rounded to 2 decimal places, and returns a ``(bmi, category)`` tuple:
      - ``< 18.5`` : ``"Underweight"``
      - ``< 25.0`` : ``"Normal"``
      - ``< 30.0`` : ``"Overweight"``
      - ``>= 30.0``: ``"Obese"``

Approach:
    1. Reject zero or negative weight/height values with ``ValueError``.
    2. Compute ``bmi = weight_kg / (height_m ** 2)``.
    3. Classify the BMI using a simple ``if / elif / else`` chain.
    4. Return ``(round(bmi, 2), category)``.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations


def bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]:
    """Compute a patient's BMI (rounded to 2 decimals) and WHO category.

    Args:
        weight_kg: Patient weight in kilograms (must be > 0).
        height_m: Patient height in meters (must be > 0).

    Returns:
        A tuple ``(bmi, category)`` where ``bmi`` is rounded to 2 decimal
        places and ``category`` is ``"Underweight"``, ``"Normal"``,
        ``"Overweight"``, or ``"Obese"``.

    Raises:
        ValueError: If ``weight_kg <= 0`` or ``height_m <= 0``.
    """
    # Reject non-positive measurements to avoid division by zero or invalid BMI.
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("weight_kg and height_m must both be strictly positive.")

    # Standard metric BMI formula: weight (kg) divided by height squared (m^2).
    bmi = weight_kg / (height_m ** 2)

    # Classify into standard clinical BMI bands.
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25.0:
        category = "Normal"
    elif bmi < 30.0:
        category = "Overweight"
    else:
        category = "Obese"

    return round(bmi, 2), category


if __name__ == "__main__":
    print(bmi_and_category(70, 1.75))  # (22.86, 'Normal')
    print(bmi_and_category(95, 1.70))  # (32.87, 'Obese')
