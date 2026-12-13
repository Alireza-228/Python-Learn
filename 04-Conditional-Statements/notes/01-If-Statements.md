# Lesson 01 — if Statements

## Learning objectives

- Understand why programs need decisions.
- Write a basic `if` statement.
- Use comparisons in a condition.
- Understand indentation and code blocks.

## 1. What is a conditional statement?

A conditional statement lets a program choose whether to execute a block of code based on a condition. The condition is evaluated in a Boolean context.

## 2. Basic syntax

```python
if condition:
    # code runs when condition is true
    print("Condition is true")
```

The colon (`:`) begins the block. The indented line belongs to that block.

## 3. Example

```python
depth_m = 125

if depth_m > 100:
    print("The depth is greater than 100 m.")
```

If the condition is false, Python skips the indented block and continues after it.

## 4. Indentation matters

Python uses indentation to define blocks. Four spaces per indentation level is the standard convention.

```python
sample_count = 12

if sample_count > 0:
    print("Samples are available.")
    print("Continue processing.")
```

Both indented statements are part of the `if` block.

## Practice

1. Create a variable named `temperature`.
2. Write an `if` statement that prints a message when temperature is above 30.
3. Check whether a sample count is greater than zero.
4. Change the values so the condition is false and observe what happens.

## Further reading

- [if statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
