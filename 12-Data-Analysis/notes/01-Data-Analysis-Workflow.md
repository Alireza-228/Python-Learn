# A Reproducible Data-Analysis Workflow

A sound analysis starts with a question and an understanding of the data—not with a chart.

## Workflow
1. Define the question and expected output.
2. Identify the source, units, schema, and collection method.
3. Preserve a read-only copy of raw data.
4. Load data and inspect dimensions, columns, types, and sample rows.
5. Check missing values, duplicates, invalid ranges, and inconsistent units.
6. Clean data using documented, reproducible rules.
7. Explore distributions and relationships.
8. Summarize and visualize with clear labels.
9. Record assumptions, limitations, and code versions.

## Pandas starter

```python
import pandas as pd
df = pd.DataFrame({"sample_id": ["A", "B", "C"], "value": [12.5, 14.0, 13.5]})
print(df.head())
print(df.info())
print(df["value"].describe())
```

Missing values are not automatically zero. Duplicate records may be valid repeated measurements or accidental copies; investigate before removing. Check units and data types. Correlation does not establish causation. The values here are fictional examples, not mining thresholds.
