# CSV, JSON, and Exceptions

## CSV
Use the `csv` module rather than splitting lines manually because fields may contain commas and quotes.

```python
import csv
with open("readings.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["sample_id", "value"])
    writer.writeheader()
    writer.writerow({"sample_id": "S-01", "value": 12.5})
```

CSV values are initially read as strings. Convert and validate them explicitly.

## JSON
JSON represents objects, arrays, strings, numbers, booleans, and null. Python's `json` module maps these to dictionaries, lists, and basic types.

```python
import json
record = {"sample_id": "S-01", "value": 12.5}
with open("sample.json", "w", encoding="utf-8") as file:
    json.dump(record, file, indent=2)
```

## Exceptions and data integrity
Handle expected errors specifically. Avoid broad silent exception handling; report useful context and do not hide corrupted or incomplete data. Keep original source data unchanged, validate required columns and units, and document transformations.

**Practice:** read a CSV file, convert one column to floats, and handle missing or invalid values explicitly.