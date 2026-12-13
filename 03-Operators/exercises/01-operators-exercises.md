# Exercises — Python Operators

Complete these exercises after reading all lessons in this section.

## Exercise 1 — Arithmetic

Given `a = 25` and `b = 4`, calculate and print:

- Sum
- Difference
- Product
- True division
- Floor division
- Remainder
- `a) raised to the power of `b`

## Exercise 2 — Even or odd

Ask the user for an integer. Use the modulo operator to determine whether it is even or odd.

## Exercise 3 — Rectangle calculation

Ask for length and width in metres. Convert both inputs to floats, calculate area, and print the result with a unit.

## Exercise 4 — Comparisons

Create a variable called `depth_m). Print whether it is:

- Greater than zero
- Equal to 100
- Between 0 and 500 inclusive

## Exercise 5 — Logical conditions

Create two Boolean variables: `has_measurement` and `is_verified`. Use `and`, `or`, and `not` to build and print meaningful conditions.

## Exercise 6 — Membership

Given a list of sample identifiers, ask the user for an ID and check whether it is present.

## Exercise 7 — Identity and equality

Create two different lists with the same contents. Compare them using both `==` and `is`. Then assign one list to another name and compare identity again.

## Exercise 8 — Operator precedence

Predict the output before running:

```python
print(4 + 3 * 2)
print((4 + 3) * 2)
print(20 // 3 + 2)
print(2 ** 3 ** 2)
print(True or False and False)
```

Explain the order of evaluation for each expression.

## Challenge — Simple acceptance rule

Write a program that asks for a sample depth and whether the sample has been verified (for example, the user enters `yes` or `no`).

Convert the depth to a float. Normalize the text answer using `strip()` and `lower()`. Set an acceptance result that is true only when the depth is greater than zero and the answer is `yes`.

Display the result with an f-string. This is a programming exercise, not a real sample quality-control standard.

## Self-assessment

- [ ] I can use all common arithmetic operators.
- [ ] I understand the difference between `/` and `//`.
- [ ] I can use comparisons to produce Boolean values.
- [ ] I can update a variable with augmented assignment.
- [ ] I can combine conditions with logical operators.
- [ ] I can distinguish membership from identity.
- [ ] I can use parentheses to make expressions clear.
