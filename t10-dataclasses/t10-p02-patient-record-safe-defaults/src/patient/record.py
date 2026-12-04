"""Problem 10.2: Patient Record with Safe Defaults — Patient Dataclass (Easy).

Problem:
    A clinic stores patient records with a name, age, and an optional list of
    allergies. Using a raw `[]` default on a dataclass is forbidden because
    mutable defaults would be shared across every patient instance.

Approach:
    Define `@dataclass class Patient` with `allergies: list[str] = field(
    default_factory=list)` so every new patient gets its own independent empty
    list by default.

Author: Ashish Srivastava
Date: 05/12/2026
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Patient:
    """Patient record with an isolated default list for allergies."""

    name: str
    age: int
    # default_factory=list creates a brand-new list for each Patient instance.
    allergies: list[str] = field(default_factory=list)
