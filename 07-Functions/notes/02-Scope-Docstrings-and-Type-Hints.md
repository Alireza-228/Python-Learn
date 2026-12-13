# Scope, Docstrings, and Type Hints

A variable created inside a function is local to that function. Avoid unnecessary global state; pass dependencies as parameters where practical.

## Docstrings

A docstring describes a function, class, or module and appears as its first statement.

```python
def mean(values):
    """Return the mean of a non-empty sequence."""
    return sum(values) / len(values)
```

## Type hints

Type hints document intended types and help editors and static checkers. Python does not automatically enforce them at runtime.

```python
def area(length: float, width: float) -> float:
    return length * width
```

Modern annotations include `list[float]` and `dict[str, float]`.

## Lambda

A lambda is a small anonymous function, often used as a short key function:

```python
records = [{"id": "B", "value": 8}, {"id": "A", "value": 3}]
records.sort(key=lambda record: record["value"])
```

Prefer a named function when the logic needs explanation or reuse.

## Practice

Add a docstring and type hints to a function that converts metres to kilometres.