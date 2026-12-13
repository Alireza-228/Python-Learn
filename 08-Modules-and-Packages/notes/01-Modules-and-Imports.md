# Modules and Imports

A module is a Python file that defines reusable functions, classes, and variables.

```python
import math
print(math.sqrt(81))
from statistics import mean
print(mean([2, 4, 6]))
```

Prefer explicit imports; avoid `from module import *`. Your own module can be imported when it is in an importable location:

```python
# calculations.py
def mean(values):
    return sum(values) / len(values)

# another script
import calculations
print(calculations.mean([2, 4, 6]))
```

Python searches locations listed in `sys.path`; the working directory and environment can affect imports. Explore standard-library modules such as `math`, `statistics`, `pathlib`, `csv`, `json`, and `datetime`.

**Practice:** create a module containing two unit-conversion functions and import them from a separate script.