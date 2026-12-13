# 8. Comprehensions and Loop Best Practices

A comprehension creates a collection from an iterable in a concise way. Learn ordinary loops first; comprehensions are another way to express a transformation or filter.

## List comprehension

```python
values = [1, 2, 3, 4]
squares = [value ** 2 for value in values]
print(squares)
```

Equivalent loop:

```python
squares = []
for value in values:
    squares.append(value ** 2)
```

## Filtering

```python
readings = [8, 12, 15, 6, 19]
higher_readings = [value for value in readings if value > 10]
print(higher_readings)
```

The threshold above is only an example, not a real-world engineering rule.

## Dictionary comprehension

```python
values = [2, 3, 4]
squares_by_value = {value: value ** 2 for value in values}
```

## Best practices

- Choose `for` when iterating over known items; choose `while` for condition-controlled repetition.
- Use meaningful variable names such as `sample_id` instead of `x` when that improves clarity.
- Keep loop bodies focused and readable.
- Avoid unnecessary nested loops when a simpler approach exists.
- Do not use a comprehension solely to create side effects; use a normal loop for actions such as printing or writing.
- Check empty inputs and boundary conditions.
- Make sure `while` loops have a clear path to termination.

## When not to use a comprehension

If the expression becomes difficult to read, spans several complicated conditions, or requires multiple side effects, use a regular loop.

## Practice

Create a new list containing the absolute value of each number in a list, first with a loop and then with a list comprehension.
