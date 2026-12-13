"""Basic if, elif, and else examples."""

depth_m = 125.0

if depth_m < 0:
    print("Invalid negative depth")
elif depth_m == 0:
    print("Zero depth")
elif depth_m < 100:
    print("Below 100 m")
else:
    print("100 m or deeper")

number = 17
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
