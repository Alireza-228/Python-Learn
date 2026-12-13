"""Examples of common built-in Python data types."""

sample_count = 18          # int
depth_m = 125.75            # float
complex_value = 2 + 3j      # complex
sample_id = "DH-001"        # str
is_verified = True          # bool
missing_value = None        # NoneType

values = [sample_count, depth_m, complex_value,
          sample_id, is_verified, missing_value]

for value in values:
    print(value, "->", type(value))
