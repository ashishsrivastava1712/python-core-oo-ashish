# 9.1 - Flooring Cost Estimator for Mixed Room Shapes

## Overview

This package demonstrates inheritance, method overriding, and runtime polymorphism by estimating flooring costs across rooms of different shapes without inspecting concrete types in the estimator logic.

## Project Structure

```text
t09-p01-flooring-cost-estimator/
├── src/
│   └── flooring/
│       ├── __init__.py
│       ├── shapes.py
│       └── estimator.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Design and Components

- `Shape`: Abstract base class establishing the `area() -> float` contract for all room shapes.
- `Rectangle(length, width)`: Validates positive dimensions and computes `length * width`.
- `Circle(radius)`: Validates a positive radius and computes `pi * radius^2`.
- `Triangle(base, height)`: Validates positive dimensions and computes `0.5 * base * height`.
- `estimate_cost(shapes, rate_per_sqm)`: Iterates over any iterable of `Shape` instances, calls `area()` polymorphically, and returns a `CostBreakdown(room_areas, total_area, total_cost)`.

## Example Usage

```python
from flooring import Circle, Rectangle, Triangle, estimate_cost

rooms = [
    Rectangle(length=6.0, width=4.5),
    Circle(radius=2.5),
    Triangle(base=5.0, height=3.2),
]

result = estimate_cost(rooms, rate_per_sqm=65.0)
print(result.room_areas)  # [27.0, 19.63, 8.0]
print(result.total_area)  # 54.63
print(result.total_cost)  # 3551.27
```

## Running the CLI

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

To run with built-in sample dimensions without prompts:

```powershell
$env:PYTHONPATH = "src"
python main.py --demo
```

## Concepts Demonstrated

- Abstract Base Classes and common interfaces
- Inheritance and method overriding
- Type-agnostic polymorphic dispatch
- Input validation for geometric measurements
