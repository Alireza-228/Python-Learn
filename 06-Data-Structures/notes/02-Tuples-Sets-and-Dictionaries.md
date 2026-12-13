# Tuples, Sets, and Dictionaries

## Tuples

A tuple is ordered and immutable. It is useful for fixed records.

```python
coordinate = (125.0, 340.0, 18.5)
x, y, elevation = coordinate
single = (5,)  # one-item tuple
```

## Sets

A set stores unique hashable values and supports membership tests and set operations.

```python
planned = {"A", "B", "C"}
completed = {"B", "C", "D"}
print(planned & completed)  # intersection
print(planned | completed)  # union
print(planned - completed)  # difference
```

Sets are not positional sequences; do not rely on item order.

## Dictionaries

A dictionary maps unique keys to values.

```python
sample = {"id": "S-101", "grade": 0.42}
print(sample["id"])
print(sample.get("density", "not recorded"))
sample["grade"] = 0.45
```

Use `items()` to iterate over key-value pairs. Keys must be hashable. `get()` avoids a `KeyError` when a key is absent.

## Choosing a structure

- List: ordered items that may change.
- Tuple: fixed ordered record.
- Set: unique values and set operations.
- Dictionary: lookup by meaningful key.

## Practice

Represent a fictional sample as a dictionary, store samples in a list, and use a set to find unique categories.