# Lesson 02 — if and else

## 1. Why use else?

An `if` statement runs its block only when its condition is true. Add `else` when you want an alternative block to run when the condition is false.

## 2. Syntax

```python
if condition:
    # runs when true
    ...
else:
    # runs when false
    ...
```

Exactly one of these two blocks executes.

## 3. Example: even or odd

```python
number = 17

if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

The modulo operator checks the remainder after division by two.

## 4. Example: positive or not positive

```python
depth_m = 0

if depth_m > 0:
    print("Positive depth")
else:
    print("Depth is zero or negative")
```

The message in the `else` branch is intentionally precise: it covers both zero and negative values.

## Practice

1. Ask the user for an integer and print whether it is even or odd.
2. Ask for a temperature and print whether it is at least 20.
3. Given a sample count, print whether any samples are available.
4. Test your programs with values that make the condition true and false.

## Further reading

- [if statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
