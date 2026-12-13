"""Introductory NumPy workflow. Install numpy in your active environment first."""
import numpy as np
measurements = np.array([12.5, 14.0, 13.5], dtype=float)
print("Count:", measurements.size)
print("Mean:", measurements.mean())
print("Values doubled:", measurements * 2)
