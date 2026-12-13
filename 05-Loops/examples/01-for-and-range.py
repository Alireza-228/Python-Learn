"""Examples of for loops and range()."""

# Iterating over a sequence
sample_ids = ["S-101", "S-102", "S-103"]
for sample_id in sample_ids:
    print("Processing:", sample_id)

# A known number of repetitions
for trial in range(1, 4):
    print(f"Trial {trial}")

# Accumulating a total
readings = [12.5, 14.0, 13.5]
total = 0.0
for reading in readings:
    total += reading

print(f"Total reading: {total:.1f}")
