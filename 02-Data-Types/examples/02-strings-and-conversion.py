"""Examples of strings, formatting, and explicit type conversion."""

sample_id = "  DH-001  "
clean_sample_id = sample_id.strip()

depth_text = "125.75"
depth_m = float(depth_text)

print(clean_sample_id.upper())
print(f"Sample {clean_sample_id} has a depth of {depth_m:.2f} m.")

whole_number_text = "12"
another_number_text = "5"

# String concatenation:
print(whole_number_text + another_number_text)

# Numeric addition after conversion:
print(int(whole_number_text) + int(another_number_text))
