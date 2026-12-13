# 2. for Loops

A `for` loop takes items from an iterable one at a time and executes its body for each item.

## Syntax

```python
for item in iterable:
    # repeated statements
    print(item)
```

The variable `item` receives the current value on each iteration. The loop ends after the iterable has no more items.

## Iterating over a string

```python
for character in "MINE":
    print(character)
```

## Iterating over measurements

```python
sample_grades = [0.42, 0.51, 0.47]

for grade in sample_grades:
    print(f"Grade: {grade:.2f}")
```

These are illustrative values, not mining acceptance criteria.

## Accumulating a result

```python
measurements = [12.5, 14.0, 13.5]
total = 0

for value in measurements:
    total += value

print("Total:", total)
```

Initialize the accumulator before the loop. Update it inside the loop.

## Common mistakes

- Forgetting the colon after the `for` statement.
- Incorrect indentation.
- Using a variable before assigning it.
- Changing the collection while iterating over it, which can lead to skipped or unexpected items.

## Practice

Print each item in a list, then calculate the sum of its numeric values.
