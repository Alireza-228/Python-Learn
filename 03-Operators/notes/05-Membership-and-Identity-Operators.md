# Lesson 05 — Membership and Identity Operators

## 1. Membership operators

The operators `in` and `not in` test whether a value is present in a sequence or collection.

```python
course = "Python Programming"
print("Python" in course)
print("Java" not in course)

sample_ids = ["DH-001", "DH-002", "DH-003"]
print("DH-002" in sample_ids)
```

For dictionaries, membership tests keys by default:

```python
sample = {"id": "DH-001", "depth_m": 125.5}
print("id" in sample)       # True
print("DH-001" in sample)   # False
```

## 2. Identity operators

The operators `is` and `is not` test whether two names refer to the same object.

```python
first = [1, 2]
second = first
third = [1, 2]

print(first is second)  # True
print(first is third)   # False
print(first == third)   # True
```

## 3. Equality versus identity

- `==` asks whether values are equal.
- `is` asks whether two references identify the same object.

Use equality for ordinary value comparisons. Use identity checks when object identity matters, especially when checking for `None`:

```python
result = None
if result is None:
    print("No result")
```

Do not use `is` to compare ordinary strings or numbers.

## Practice

1. Check whether a sample ID exists in a list.
2. Check whether a substring exists in a text value.
3. Create two separate lists with the same contents and compare them with `==` and `is`.
4. Assign one list to a second name and compare identity.
5. Check whether a variable is `None` using `is None`.

## Further reading

- [Membership test operations](https://docs.python.org/3/reference/expressions.html#membership-test-operations)
- [Identity comparisons](https://docs.python.org/3/reference/expressions.html#is-not)
