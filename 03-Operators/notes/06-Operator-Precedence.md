# Lesson 06 — Operator Precedence

## 1. What is precedence?

Operator precedence determines how parts of an expression are grouped when parentheses do not explicitly specify the order.

```python
result = 2 + 3 * 4
print(result)  # 14
```

Multiplication is evaluated before addition.

```python
print((2 + 3) * 4)  # 20
```

## 2. A simplified precedence guide

From higher to lower precedence for common operators:

1. Parentheses and grouping
2. Exponentiation (`**`)
3. Unary plus and minus (`+x`, `-x`)
4. Multiplication, division, floor division, modulo (`*`, `/`, `//`, `%`)
5. Addition and subtraction (`+`, `-`)
6. Comparisons, membership, and identity
7. `not`
8. `and`
9. `or`

This is a beginner-oriented summary, not the complete language reference.

## 3. Parentheses improve readability

```python
depth_m = 120
is_valid = (depth_m > 0) and (depth_m < 500)
print(is_valid)
```

## 4. Exponentiation associativity

Exponentiation groups from right to left:

```python
print(2 ** 3 ** 2)     # 512
print((2 ** 3) ** 2)   # 64
```

## Practice

Predict each result before running the code:

1. `5 + 2 * 3`
2. `(5 + 2) * 3`
3. `18 / 3 + 2`
4. `2 ** 3 ** 2`
5. `True or False and False`

Then run the expressions and explain the order of evaluation.

## Further reading

- [Operator precedence](https://docs.python.org/3/reference/expressions.html#operator-precedence)
