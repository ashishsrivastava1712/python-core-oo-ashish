# 9.3 - Report Exporters Using ABC and a Factory

## Overview

This package implements a pluggable reporting utility that exports tabular records into CSV, JSON, and HTML formats using an Abstract Base Class (`Exporter`) paired with a Factory function (`get_exporter`).

## Project Structure

```text
t09-p03-report-exporters-factory/
├── src/
│   └── exporters/
│       ├── __init__.py
│       ├── base.py
│       ├── csv_exporter.py
│       ├── json_exporter.py
│       ├── html_exporter.py
│       └── factory.py
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Supported Formats

| Extension | Concrete Exporter | Output Style |
|---|---|---|
| `.csv` | `CsvExporter` | Header row + comma-separated rows |
| `.json` | `JsonExporter` | Indented JSON array of objects |
| `.html` | `HtmlExporter` | Escaped `<table>` with `<thead>` and `<tbody>` |

Requesting any unregistered format raises `UnsupportedFormatError`.

## Example Usage

```python
from exporters import get_exporter

rows = [
    {"region": "North", "units": 142, "revenue_inr": 284000},
    {"region": "West", "units": 118, "revenue_inr": 236000},
]

csv_text = get_exporter(".csv").export(rows)
json_text = get_exporter(".json").export(rows)
html_text = get_exporter(".html").export(rows)
```

## Running the Demo

From the problem directory:

```powershell
$env:PYTHONPATH = "src"
python main.py
```

## Concepts Demonstrated

- Abstract Base Classes (`abc.ABC` and `@abstractmethod`)
- Concrete format implementations sharing one polymorphic contract
- Factory pattern for decoupling caller code from concrete classes
- Safe HTML escaping and CSV/JSON serialization
- Custom domain exceptions (`UnsupportedFormatError`)
