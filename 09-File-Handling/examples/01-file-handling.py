"""Write and read a small CSV file using the standard library."""
import csv
from pathlib import Path

path = Path("example_readings.csv")
rows = [{"sample_id": "S-01", "value": 12.5}, {"sample_id": "S-02", "value": 14.0}]
with path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["sample_id", "value"])
    writer.writeheader()
    writer.writerows(rows)
with path.open("r", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["sample_id"], float(row["value"]))
