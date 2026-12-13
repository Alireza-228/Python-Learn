"""Summarize fictional sample values; not an operational mining standard."""
values = [12.4, 15.1, 9.8, 13.2, 11.5]
if not values:
    raise ValueError("No sample values supplied")
count = len(values)
mean_value = sum(values) / count
print(f"Count: {count}")
print(f"Minimum: {min(values):.2f}")
print(f"Maximum: {max(values):.2f}")
print(f"Mean: {mean_value:.2f}")
