"""A minimal Pandas exploration example. Install pandas first."""
import pandas as pd

df = pd.DataFrame({"sample_id": ["A-01", "A-02", "A-03", "A-04"], "value": [12.4, 15.1, 9.8, 13.2]})
print(df.head())
print("Summary:")
print(df["value"].describe())
print("Above mean:")
print(df[df["value"] > df["value"].mean()])
