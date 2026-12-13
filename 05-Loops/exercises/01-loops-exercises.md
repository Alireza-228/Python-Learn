# Loops — Exercises

Solve these exercises without looking up complete solutions. First write your approach in plain language, then implement it in Python.

## Beginner

1. Use a `for` loop to print the integers from 1 to 10.
2. Use `range()` to print all multiples of 3 from 3 through 30.
3. Given `readings = [12.5, 14.0, 13.5, 11.0]`, calculate and print the total.
4. Given a string, count how many times the letter `a` appears. Consider both uppercase and lowercase letters.

## Intermediate

5. Ask the user for numbers repeatedly until they enter `0`. Then print the sum of the entered nonzero numbers.
6. Given a list of numeric values, count how many are positive, negative, and equal to zero.
7. Search a list for a target value. Print whether it was found. Use a loop `else` clause.
8. Use `enumerate()` to print each sample ID with a row number starting at 1.
9. Given two lists of equal length—sample IDs and measurements—use `zip()` to print each pair. What could go wrong if the lists have different lengths?

## Challenge: Simple Sample Summary

You are given this fictional dataset:

```python
sample_ids = ["A-01", "A-02", "A-03", "A-04", "A-05"]
values = [12.4, 15.1, 9.8, 13.2, 11.5]
```

Write a program that:

- Checks that both lists have the same length.
- Prints each ID and its corresponding value.
- Calculates the total and arithmetic mean.
- Counts how many values are greater than the mean.
- Reports the minimum and maximum values.

These values are invented for programming practice. They are not specifications, cut-off grades, or quality-control rules for an actual mine.

## Reflection

1. When would you choose `while` instead of `for`?
2. Explain the difference between `break` and `continue`.
3. Why can modifying a list while iterating over it cause problems?
4. When is a regular loop clearer than a comprehension?

## Completion checklist

- [ ] I can write a `for` loop.
- [ ] I understand the start, stop, and step arguments of `range()`.
- [ ] I can write a terminating `while` loop.
- [ ] I can use `break`, `continue`, and `pass` correctly.
- [ ] I can iterate over strings, lists, and dictionaries.
- [ ] I can use `enumerate()` and `zip()`.
- [ ] I can write a simple list comprehension.
