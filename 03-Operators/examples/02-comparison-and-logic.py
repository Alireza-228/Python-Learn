"""Practice comparisons and logical operators."""

depth_m = 125.0
sample_is_valid = True

print("Depth is positive:", depth_m > 0)
print("Depth is within range:", 0 < depth_m < 500)

accepted = (depth_m > 0) and sample_is_valid
print("Sample accepted:", accepted)

sample_ids = ["DH-001", "DH-002", "DH-003"]
print("DH-002 exists:", "DH-002" in sample_ids)

result = None
print("Result is missing:", result is None)
