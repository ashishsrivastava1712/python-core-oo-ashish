"""Patient BMI Screening package.

Provides clinical body-mass index computation and risk-band classification
for patient check-in workflows.

Author: Ashish Srivastava
Date: 02/12/2026
"""

from __future__ import annotations

from bmi_screening.bmi import bmi_and_category

__all__ = ["bmi_and_category"]
