# Lesson 06 — Conditional Expressions

## 1. What is a conditional expression?

A conditional expression chooses one of two values based on a condition. It is sometimes called a ternary expression.

Syntax:

```python
value_if_true if condition else value_if_false
```

## 2. Example

```python
temperature = 28
status = "Warm" if temperature >= 25 else "Cool"

print(status)
```

The condition is evaluated first. If it is true, the expression produces the value before `if`; otherwise it produces the value after `else`.

## 3. Use it when it improves clarity

A conditional expression is useful for a short choice between two values:

```python
number = 9
kind = "Even" if number % 2 == 0 else "Odd"
print(kind)
```

For multiple branches or several statements, use a regular `if` / `elif` / `else` structure. Avoid deeply nested conditional expressions.

## Practice

1. Set a variable to `"Pass"` or `"Fail"` depending on a score threshold.
2. Use a conditional expression to label a number even or odd.
3. Convert a short two-branch `if` / `else` assignment into a conditional expression.
4. Explain why a multi-branch decision is usually clearer with `if` / `elif` / `else`.

## Further reading

- [Conditional expressions](https://docs.python.org/3/reference/expressions.html#conditional-expressions)
