# Lesson 04 — Logical Operators

## 1. The three logical operators

| Operator | Meaning |
|---|---|
| `and` | True when both operands are truthy |
| `or` | True when at least one operand is truthy |
| `not` | Reverses the truth value |

```python
print(True and True)   # True
print(True and False)  # False
print(True or False)   # True
print(not True)        # False
```

## 2. Combining comparisons

```python
depth_m = 125
is_sample_valid = True

accepted = depth_m > 0 and is_sample_valid
print(accepted)
```

Use parentheses when they make a complex condition easier to read.

## 3. Short-circuit evaluation

Python evaluates logical expressions from left to right and may skip the second operand when the result is already determined.

- In `A and B`, if A is falsy, B is not evaluated.
- In `A or B`, if A is truthy, B is not evaluated.

```python
values = []

if values and values[0] > 0:
    print("First value is positive")
else:
    print("The list is empty or its first value is not positive")
```

## 4. Logical operators return operands

In Python, `and` and `or` return one of their operands, not necessarily a Boolean value. Remember this distinction when assigning their result to a variable.

## Practice

1. Check whether a number is greater than 0 and less than 100.
2. Check whether a user-entered value is either `"yes"` or `"y"`.
3. Use `not` to reverse a Boolean variable.
4. Explain why `items and items[0]` does not access the first element when `items` is empty.
5. Predict the result of `0 or "Python"` and `"A" and "B"`.

## Further reading

- [Boolean operations](https://docs.python.org/3/reference/expressions.html#boolean-operations)
