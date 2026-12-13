# Lesson 02 — Comparison Operators

## Learning objectives

- Compare numeric and text values.
- Use comparison operators to produce Boolean results.
- Distinguish equality from assignment.

## 1. Comparison operators

| Operator | Meaning | Example |
|---|---|---|
| `==` | Equal to | `5 == 5` |
| `!=` | Not equal to | `5 != 3` |
| `>` | Greater than | `8 > 4` |
| `<` | Less than | `2 < 7` |
| `>=` | Greater than or equal to | `5 >= 5` |
| `<=` | Less than or equal to | `4 <= 6` |

A comparison evaluates to `True` or `False`.

```python
depth_m = 125.0
print(depth_m > 100)
print(depth_m == 125)
print(depth_m != 0)
```

## 2. Equality is not assignment

- `=` assigns a value to a name.
- `==` compares two values.

```python
sample_count = 12
print(sample_count == 12)
```

## 3. Comparing strings

Strings can also be compared. Equality checks whether their contents are equal. Ordering comparisons follow lexicographic Unicode ordering and may be case-sensitive.

```python
print("python" == "python")  # True
print("Python" == "python")  # False
print("apple" < "banana")    # True
```

## 4. Chained comparisons

Python allows comparisons to be chained:

```python
temperature = 22
print(10 < temperature < 30)
```

## Practice

1. Compare two measurements and print which comparison is true.
2. Check whether a sample count is equal to zero.
3. Check whether a value is between 10 and 20 using a chained comparison.
4. Compare `"Python"` and `"python"`; explain the result.
5. Write one example that uses `=` and another that uses `==`.

## Further reading

- [Comparisons](https://docs.python.org/3/reference/expressions.html#comparisons)
