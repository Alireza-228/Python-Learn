# Choosing and Using Python Libraries

Python includes a standard library and a large ecosystem of external packages. Install third-party packages in a project-specific virtual environment.

## NumPy
NumPy provides efficient multidimensional arrays and vectorized numerical operations.

```python
import numpy as np
values = np.array([2.0, 4.0, 6.0])
print(values.mean())
print(values * 2)
```

## Pandas and Matplotlib
Pandas provides labeled Series and DataFrames for data cleaning, filtering, grouping, and file input/output. Matplotlib creates visualizations such as line plots, scatter plots, and histograms. Label axes, units, and data provenance.

## SciPy
SciPy builds on NumPy and provides scientific algorithms, including optimization, statistics, and signal processing tools.

## Responsible workflow
Read package documentation, verify units and assumptions, record package versions, and test results against known examples. Do not treat a library output as automatically correct.
