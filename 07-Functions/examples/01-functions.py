"""Reusable functions for simple measurement calculations."""
def arithmetic_mean(values: list[float]) -> float:
    """Return the mean of a non-empty list of numeric values."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)

def convert_metres_to_kilometres(metres: float) -> float:
    """Convert metres to kilometres."""
    return metres / 1000

if __name__ == "__main__":
    data = [12.0, 15.0, 18.0]
    print(f"Mean: {arithmetic_mean(data):.2f}")
    print(f"Distance: {convert_metres_to_kilometres(2500):.2f} km")
