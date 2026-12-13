"""Examples of while loops and loop-control statements."""

# A while loop with a clear termination condition
remaining = 3
while remaining > 0:
    print("Remaining:", remaining)
    remaining -= 1

# continue skips selected iterations
for number in range(1, 6):
    if number == 3:
        continue
    print("Included:", number)

# break stops the loop when the target is found
target = "S-102"
sample_ids = ["S-101", "S-102", "S-103"]

for sample_id in sample_ids:
    if sample_id == target:
        print("Found:", sample_id)
        break
else:
    print("Target was not found")
