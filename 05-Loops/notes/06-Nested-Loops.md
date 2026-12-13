# 6. Nested Loops

A **nested loop** is a loop inside another loop. For every iteration of the outer loop, the inner loop runs through its own iterations.

## Example

```python
for row in range(1, 4):
    for column in range(1, 3):
        print(f"row={row}, column={column}")
```

The inner loop runs twice for each of the three outer iterations, producing six combinations.

## Simple grid

```python
for row in range(3):
    for column in range(4):
        print("*", end=" ")
    print()
```

The final `print()` moves to a new line after each row.

## Counting total iterations

If the outer loop runs `m` times and the inner loop runs `n` times per outer iteration, the inner body runs `m * n` times.

## Practical applications

Nested loops can compare pairs of values, process rows and columns, or build small tables. For large datasets, nested loops may be slow; later you will learn more efficient approaches with Python libraries.

## Common mistakes

- Misunderstanding which loop a `break` exits: it exits only the nearest enclosing loop.
- Incorrect indentation.
- Accidentally creating too many iterations.

## Practice

Print a multiplication table for integers 1 through 5 using nested loops.
