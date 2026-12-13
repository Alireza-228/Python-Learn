# Exercises — Conditional Statements

Complete these exercises after reading all lessons in this section.

## Exercise 1 — Positive, negative, or zero

Ask the user for a number. Convert it to a float and use `if`, `elif`, and `else` to classify it.

## Exercise 2 — Even or odd

Ask for an integer and use the modulo operator with an `if` / `else` statement to determine whether it is even or odd.

## Exercise 3 — Score classification

Ask for a score from 0 to 100. First check whether the score is within the valid range. If valid, classify it using these example categories:

- 90 or higher: Excellent
- 75 to less than 90: Good
- 60 to less than 75: Pass
- Below 60: Needs improvement

If the input is outside 0–100, display an invalid-score message.

## Exercise 4 — Depth classification

Ask for a depth in metres. Classify it as:

- Negative: invalid input
- Zero: zero depth
- Greater than zero and below 100: below 100 m
- 100 or greater: at least 100 m

These are practice categories, not an engineering standard.

## Exercise 5 — Combining conditions

Create variables `depth_m`, `is_verified`, and `is_blocked`. Print an acceptance message only when depth is positive, the record is verified, and it is not blocked.

## Exercise 6 — Nested conditions

Ask the user for a username. If it is not empty, ask for a confirmation answer. Display a different message depending on both answers. This is a learning exercise, not a secure authentication system.

## Exercise 7 — Conditional expression

Use a conditional expression to assign `"Even"` or `"Odd"` to a variable based on an integer.

## Exercise 8 — Predict the output

Predict the output before running:

```python
x = 12

if x > 10:
    print("A")
    if x < 20:
        print("B")
    else:
        print("C")
else:
    print("D")

print("E")
```

Explain which conditions are true and why.

## Challenge — Simple sample record check

Ask for a sample ID, a depth in metres, and a verification response (`yes` or `no`).

1. Remove surrounding spaces from text input.
2. Convert depth to a float.
3. Check that the ID is not empty.
4. Check that depth is positive.
5. Check that the verification response is `yes`.
6. Print a clear result using conditional statements.

Use fictional practice data only. This exercise does not define real laboratory acceptance criteria.

## Self-assessment

- [ ] I can write an `if` statement with correct indentation.
- [ ] I can use `else` for an alternative branch.
- [ ] I can build multi-branch decisions with `elif`.
- [ ] I understand nested conditions.
- [ ] I can combine conditions with `and`, `or`, and `not`.
- [ ] I can use a conditional expression when it improves clarity.
- [ ] I can trace the order in which conditions are checked.
