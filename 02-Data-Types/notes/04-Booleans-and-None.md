# Lesson 04 — Booleans and None

## 1. Boolean values

The Boolean type (`bool`) has exactly two values:

- `True`
- `False`

The capitalization matters.

```python
is_valid = True
has_error = False

print(type(is_valid))
print(is_valid)
```

Boolean values are often produced by comparisons and are used in conditional statements.

## 2. Comparisons produce Boolean values

```python
depth = 120

print(depth > 100)
print(depth == 120)
print(depth != 0)
```

Each comparison evaluates to either `True` or `False`.

## 3. Truthy and falsy values

In a Boolean context, some values behave as false and others behave as true.

Common falsy values include:

- `False`
- `None`
- Numeric zero, such as `0` and `0.0`
- Empty strings, such as `""`
- Empty collections, such as `[]` and `{}`

Most other values are truthy. You can inspect the Boolean interpretation with `bool()`:

```python
print(bool(0))
print(bool(5))
print(bool(""))
print(bool("Python"))
```

Do not confuse a value being falsy with it being equal to `False`. For example, `0` is falsy but is an integer.

## 4. The None value

`None` represents the absence of a value. Its type is `NoneType`.

```python
result = None

print(result)
print(type(result))
```

Use `is None` to check whether a value is `None`:

```python
if result is None:
    print("No result is available yet.")
```

The `is` operator checks object identity. For the None check, use `is None` rather than `== None`.

## Practice

1. Create two Boolean variables and print their values and types.
2. Compare two numbers and store the result in a variable.
3. Test the Boolean interpretation of zero, a non-empty string, and an empty list.
4. Create a variable with the value `None` and check it using `is None`.
5. Explain why `0`, `""`, and `None` are different values even though they are falsy.

## Further reading

- [Boolean type](https://docs.python.org/3/library/stdtypes.html#boolean-type-bool)
- [Truth value testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)
