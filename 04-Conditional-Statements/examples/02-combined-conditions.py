"""Examples of nested and combined conditions."""

depth_m = 125.0
is_verified = True
is_blocked = False

# Nested conditions
if depth_m > 0:
    if is_verified:
        print("Nested check: record passed.")
    else:
        print("Nested check: record is not verified.")
else:
    print("Nested check: depth must be positive.")

# Equivalent concise decision for these two checks
if depth_m > 0 and is_verified:
    print("Combined check: record passed.")

# Conditional expression
status = "Ready" if depth_m > 0 and not is_blocked else "Not ready"
print(status)
