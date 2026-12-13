# 1. Introduction to Loops

A **loop** repeats a block of code. Loops help automate repetitive work, process datasets, and perform calculations without writing the same statements many times.

## Why use a loop?

Imagine calculating the total of five sample measurements. You could write five addition statements, but a loop can process any number of measurements using the same logic.

## The two main loop types

- `for`: iterates over the items of an iterable, such as a string, list, or range.
- `while`: repeats while a condition remains true.

## A first example

```python
for number in [1, 2, 3]:
    print(number)
```

The indented line is the loop body. Python executes it once for each item.

## Important vocabulary

- **Iteration:** one pass through the loop body.
- **Iterable:** an object that can provide its items one at a time.
- **Loop body:** the indented statements repeated by the loop.
- **Termination:** the point at which the loop finishes.

## Choosing a loop

Use `for` when you have a sequence or collection to process. Use `while` when repetition depends on a condition that may change during execution.

## Check your understanding

1. What is an iteration?
2. Which loop is usually suitable for processing every item in a list?
3. Why must a loop eventually terminate in most programs?
