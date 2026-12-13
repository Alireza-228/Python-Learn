"""Linear search and binary search examples."""
def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1

def binary_search(sorted_values, target):
    """Return index of target in sorted_values, or -1 if absent."""
    left, right = 0, len(sorted_values) - 1
    while left <= right:
        middle = (left + right) // 2
        if sorted_values[middle] == target:
            return middle
        if sorted_values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1

numbers = [2, 4, 6, 8, 10, 12]
print(linear_search(numbers, 8))
print(binary_search(numbers, 8))
