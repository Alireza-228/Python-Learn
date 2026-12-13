# Defining and Calling Functions

A function is a named, reusable block of code. Define it with `def`.

```python
def calculate_total(values):
    return sum(values)

result = calculate_total([2, 3, 4])
print(result)
```

Parameters are names in the definition; arguments are values supplied in a call. `return` sends a result to the caller. If no return statement is reached, Python returns `None`.

## Defaults and keyword arguments

```python
def greet(name, prefix="Hello"):
    return f"{prefix}, {name}!"

print(greet("Sam"))
print(greet(name="Alex", prefix="Welcome"))
```

Avoid mutable default arguments such as `items=[]`; use `None` and create a new list inside the function.

## Design

Give each function a clear responsibility and meaningful name. Prefer returning data over printing inside a function so callers can reuse the result.

## Practice

Write a function that receives numeric measurements and returns their mean. Decide how it handles an empty list.