# Lesson 04 — Nested if Statements

## 1. What is a nested condition?

A nested `if` statement is an `if` statement placed inside another conditional block. It is useful when a second decision should be considered only after a first condition is satisfied.

## 2. Example

```python
depth_m = 125
is_verified = True

if depth_m > 0:
    if is_verified:
        print("The record passed these example checks.")
    else:
        print("The record has not been verified.")
else:
    print("Depth must be positive.")
```

The inner condition is checked only when the outer condition is true.

## 3. Avoid unnecessary nesting

Sometimes a combined condition is simpler:

```python
if depth_m > 0 and is_verified:
    print("The record passed these example checks.")
```

Choose the form that makes the logic easiest to understand. Deeply nested conditions can become difficult to maintain.

## Practice

1. Ask for a password. If it is not empty, check whether it has at least eight characters.
2. Check whether a measurement is positive, then check whether it is within an example upper limit.
3. Rewrite one nested example using a combined condition.
4. Explain when nesting makes a program clearer.

## Further reading

- [if statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
