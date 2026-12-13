# Lesson 01 — Arithmetic Operators

## Learning objectives

- Use Python's arithmetic operators.
- Distinguish ordinary division from floor division.
- Calculate remainders and powers.
- Apply arithmetic to simple engineering-style examples.

## 1. The main arithmetic operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition | `8 + 3` | `11` |
| `-` | Subtraction | `8 - 3` | `5` |
| `*` | Multiplication | `8 * 3` | `24` |
| `/` | Division | `8 / 2` | `4.0` |
| `//` | Floor division | `8 // 3` | `2` |
| `%` | Modulo (remainder) | `8 % 3` | `2` |
| `**` | Exponentiation | `2 ** 3` | `8` |

## 2. Division and floor division

The `/` operator performs true division and returns a float:

```python
print(10 / 2)  # 5.0
print(7 / 2)   # 3.5
```

The `//` operator performs floor division: it rounds the quotient down toward negative infinity.

```python
print(7 // 2)    # 3
print(-7 // 2)   # -4
```

## 3. Modulo

The modulo operator returns the remainder associated with floor division.

```python
print(7 % 2)   # 1
print(10 % 5)  # 0
```

It is often useful for checking divisibility:

```python
number = 18
print(number % 2 == 0)  # True: number is even
```

## 4. Exponentiation

Use `**` to raise a number to a power:

```python
print(3 ** 2)  # 9
print(2 ** 5)  # 32
```

## 5. A simple engineering calculation

```python
length_m = 12.5
width_m = 4.0
area_m2 = length_m * width_m

print(f"Area: {area_m2} m^2")
```

The example illustrates arithmetic only; real engineering calculations also require appropriate assumptions, units, and validation.

## Practice

1. Calculate the sum, difference, product, and quotient of 25 and 4.
2. Find the quotient and remainder of 25 divided by 4 using `//` and `%`.
3. Check whether 2026 is even.
4. Calculate the area of a rectangle with length 15.2 m and width 6 m.
5. Predict the result of `-7 // 2` and explain why it is not `-3`.

## Further reading

- [Numeric types and arithmetic operations](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex)
- [Expressions](https://docs.python.org/3/reference/expressions.html)
