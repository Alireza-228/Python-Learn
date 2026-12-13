# 7. Iterating Over Collections

A `for` loop can iterate over strings and collection types. This is one of the most common patterns in Python.

## Lists

```python
readings = [10.2, 11.4, 9.8]

for reading in readings:
    print(reading)
```

## Strings

```python
label = "SAMPLE"

for character in label:
    print(character)
```

## Dictionaries

Iterating over a dictionary directly gives its keys. Use `items()` to get key-value pairs.

```python
sample_data = {"A": 12.4, "B": 13.1}

for sample_id, value in sample_data.items():
    print(sample_id, value)
```

## enumerate()

Use `enumerate()` when you need both an index and an item.

```python
for index, reading in enumerate(readings, start=1):
    print(index, reading)
```

## zip()

Use `zip()` to process corresponding items from multiple iterables.

```python
sample_ids = ["A", "B", "C"]
grades = [0.42, 0.51, 0.47]

for sample_id, grade in zip(sample_ids, grades):
    print(sample_id, grade)
```

By default, `zip()` stops when the shortest input is exhausted. If matching lengths are required, validate them explicitly.

## Avoid modifying a list while iterating

If you need to filter a list, build a new list rather than removing items from the same list during iteration.

## Practice

Given a list of readings, print each reading with a one-based row number using `enumerate()`.
