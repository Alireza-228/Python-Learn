# Lesson 05 — Combining Conditions

## 1. Use and, or, and not

Logical operators let you combine or reverse conditions.

- `and`: all required conditions must be truthy.
- `or`: at least one condition must be truthy.
- `not`: reverses a truth value.

## 2. Example with and

```python
depth_m = 125
is_verified = True

if depth_m > 0 and is_verified:
    print("Record accepted by these example checks.")
```

Both conditions must be true.

## 3. Example with or

```python
role = "student"

if role == "student" or role == "teacher":
    print("Educational access")
```

The block runs when at least one condition is true.

## 4. Example with not

```python
is_complete = False

if not is_complete:
    print("Work is not complete.")
```

## 5. Parentheses and readability

Use parentheses to make complex conditions easier to follow:

```python
age = 22
has_access_code = True
is_blocked = False

if (age >= 18 and has_access_code) and not is_blocked:
    print("Access granted")
```

This is only a programming example; real access-control systems need much stronger validation and security.

## Practice

1. Check whether a number is between 1 and 100 inclusive.
2. Check whether a response is either `"yes"` or `"y"`.
3. Use `not` to print a message when a task is incomplete.
4. Build a condition requiring a positive depth and a verified record.
5. Add parentheses to a complex condition to make its logic clearer.

## Further reading

- [Boolean operations](https://docs.python.org/3/reference/expressions.html#boolean-operations)
