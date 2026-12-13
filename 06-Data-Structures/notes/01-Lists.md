# Lists

A list is an ordered, mutable collection. It can contain values of different types, although a consistent type is often easier to process.

```python
readings = [12.4, 15.1, 9.8]
print(readings[0])
print(readings[-1])
print(readings[1:])
readings.append(13.2)
```

Indexes start at zero. Slices use an exclusive stop index. Common methods include `append()`, `extend()`, `insert()`, `remove()`, `pop()`, `sort()`, and `reverse()`. Methods such as `sort()` mutate the list and return `None`.

## Copying

`b = a` creates another reference to the same list. Use `a.copy()` for a shallow copy. Nested mutable objects require a deeper copy when independent nested data is needed.

## Practice

Create a list of fictional sample measurements, append and remove values, and print the minimum and maximum.